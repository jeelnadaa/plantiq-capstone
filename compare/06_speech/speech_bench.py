"""Speech-to-text benchmark for PlantIQ (Module 3 voice input).

The 75 advisory questions (54 English, 21 Kannada) from 03_rag are synthesised with Microsoft Edge neural voices
(two Indian voices per language), optionally mixed with noise at 10 dB SNR, and transcribed with the app's own
`SpeechToText` service (backend/app/services/voice.py) with the cloud fallbacks off. Reported:

  * word error rate (English) and character error rate (Kannada and English),
  * transcription latency on the local GPU,
  * end-to-end effect: PlantIQ Recall@3 when retrieval runs on the transcript instead of the typed question
    (language router offline for both, so only the input text differs).

Run from the repo root with the backend venv:
    backend/.venv/Scripts/python compare/06_speech/speech_bench.py [--synth-only] [--lang en|kn|all]

The Kannada model (ai4bharat/indic-conformer-600m-multilingual) is gated on Hugging Face: accept its licence and set
HF_TOKEN before running --lang kn. The English model (Svarah Indian-English Whisper) is public.
"""
from __future__ import annotations

import argparse
import asyncio
import io
import json
import os
import re
import statistics
import sys
import time
import unicodedata
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
COMPARE = HERE.parent
REPO = COMPARE.parent
CLIPS = HERE / "clips"
OUT = COMPARE / "results" / "speech"
VOICES = {"en": ["en-IN-NeerjaNeural", "en-IN-PrabhatNeural"], "kn": ["kn-IN-SapnaNeural", "kn-IN-GaganNeural"]}
SNR_DB = 10.0
SEED = 42


def load_questions() -> list[dict]:
    qs = json.loads((COMPARE / "03_rag" / "questions_curated.json").read_text(encoding="utf-8"))
    return [q for q in qs if not q.get("out_of_kb")]


# ---------------------------------------------------------------- synthesis
async def _synth_one(text: str, voice: str, path: Path) -> None:
    import edge_tts

    for attempt in range(10):
        try:
            await edge_tts.Communicate(text, voice).save(str(path))
            if path.stat().st_size > 1000:
                return
        except Exception:  # transient network errors / throttling
            await asyncio.sleep(min(60, 5 * (attempt + 1)))
    raise RuntimeError(f"TTS failed for {path.name}")


def synthesise(qs: list[dict], langs: list[str]) -> None:
    CLIPS.mkdir(parents=True, exist_ok=True)

    async def run():
        for q in qs:
            if q["lang"] not in langs:
                continue
            for v in VOICES[q["lang"]]:
                p = CLIPS / f"{q['id']}_{v}.mp3"
                if not p.exists() or p.stat().st_size < 1000:
                    await _synth_one(q["question"], v, p)
    asyncio.run(run())


def add_noise(audio_mp3: bytes, snr_db: float, rng: np.random.Generator) -> bytes:
    """Decode to 16 kHz PCM, add white Gaussian noise at the given SNR, return WAV bytes."""
    import soundfile as sf
    from app.services.voice import decode_to_pcm16k

    pcm = decode_to_pcm16k(audio_mp3, "mp3")
    p_sig = float(np.mean(pcm ** 2)) or 1e-9
    noise = rng.normal(0.0, np.sqrt(p_sig / (10 ** (snr_db / 10))), size=pcm.shape).astype(np.float32)
    buf = io.BytesIO()
    sf.write(buf, np.clip(pcm + noise, -1, 1), 16000, format="WAV")
    return buf.getvalue()


# ---------------------------------------------------------------- metrics
def norm_en(t: str) -> str:
    t = t.lower().replace("%", " percent ")
    t = re.sub(r"[^a-z0-9\s]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def norm_kn(t: str) -> str:
    t = unicodedata.normalize("NFC", t)
    t = re.sub(r"[^ಀ-೿0-9a-zA-Z\s]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def recall_at3(rag, retrieve, R, DISEASE_TOPIC, q: dict, text: str) -> float:
    _, info, _ = retrieve(disease=q["disease"], question=text, rag=rag, llm=None, language=q["lang"])
    hits = [r["text"] for r in rag.search(info["query"], top_k=3, topic_filter=DISEASE_TOPIC.get(q["disease"]),
                                          rerank_query=info["rerank_query"])]
    return R.retrieval_metrics(R.chunk_relevance(hits, list(q["evidence"])), ks=(3,))["recall@3"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--synth-only", action="store_true")
    ap.add_argument("--lang", default="all", choices=["en", "kn", "all"])
    args = ap.parse_args()
    langs = ["en", "kn"] if args.lang == "all" else [args.lang]

    qs = load_questions()
    synthesise(qs, ["en", "kn"])  # always build every clip so the Kannada set is ready
    print("clips:", len(list(CLIPS.glob("*.mp3"))))
    if args.synth_only:
        return

    os.environ.update({"ENABLE_LOCAL_STT": "true", "GROQ_API_KEY": "", "GEMINI_API_KEY": ""})
    sys.path.insert(0, str(REPO / "backend"))
    sys.path.insert(0, str(COMPARE))
    sys.path.insert(0, str(COMPARE / "03_rag"))
    import jiwer
    from app.services.voice import SpeechToText
    from common import config, env
    from common import rag_eval as R
    from plantiq_rag_snapshot.advisory import retrieve
    from plantiq_rag_snapshot.build import build_retriever
    from plantiq_rag_snapshot.chunking import DISEASE_TOPIC
    from plantiq_rag_snapshot.profiles import QUALITY

    device = env.require_cuda().type
    rag = build_retriever(QUALITY, config.KB_DIR, config.RAG_INDEX / f"pq_{QUALITY.name}", device=device)
    stt = SpeechToText(llm=None)
    rng = np.random.default_rng(SEED)
    OUT.mkdir(parents=True, exist_ok=True)

    rows, typed_r3 = [], {}
    for q in qs:
        if q["lang"] not in langs:
            continue
        typed_r3[q["id"]] = recall_at3(rag, retrieve, R, DISEASE_TOPIC, q, q["question"])
        for v in VOICES[q["lang"]]:
            mp3 = (CLIPS / f"{q['id']}_{v}.mp3").read_bytes()
            for cond, audio, kind in (("clean", mp3, "mp3"), ("noise10dB", add_noise(mp3, SNR_DB, rng), "wav")):
                t0 = time.perf_counter()
                res = stt.transcribe(audio, f"clip.{kind}", q["lang"], kind)
                ms = (time.perf_counter() - t0) * 1000
                hyp = res.get("text", "")
                if not res.get("provider"):
                    raise SystemExit(f"STT failed for {q['lang']}: {res.get('details')}")
                nrm = norm_en if q["lang"] == "en" else norm_kn
                ref_n, hyp_n = nrm(q["question"]), nrm(hyp)
                rows.append({
                    "id": q["id"], "lang": q["lang"], "voice": v, "condition": cond, "provider": res["provider"],
                    "reference": q["question"], "hypothesis": hyp, "ms": round(ms, 1),
                    "wer": jiwer.wer(ref_n, hyp_n) if hyp_n else 1.0,
                    "cer": jiwer.cer(ref_n, hyp_n) if hyp_n else 1.0,
                    "recall3_typed": typed_r3[q["id"]],
                    "recall3_spoken": recall_at3(rag, retrieve, R, DISEASE_TOPIC, q, hyp) if hyp else 0.0,
                })
                print(f"{q['id']} {v[:12]:12s} {cond:9s} wer={rows[-1]['wer']:.2f} {ms:6.0f} ms  {hyp[:70]}")

    summary = {}
    for lang in langs:
        for cond in ("clean", "noise10dB"):
            rs = [r for r in rows if r["lang"] == lang and r["condition"] == cond]
            if not rs:
                continue
            # corpus-level error rates (total errors / total reference words or characters)
            nrm = norm_en if lang == "en" else norm_kn
            refs = [nrm(r["reference"]) for r in rs]
            hyps = [nrm(r["hypothesis"]) or "x" for r in rs]
            summary[f"{lang}/{cond}"] = {
                "n_clips": len(rs), "n_questions": len({r["id"] for r in rs}),
                "wer": jiwer.wer(refs, hyps), "cer": jiwer.cer(refs, hyps),
                "median_ms": statistics.median(r["ms"] for r in rs),
                "recall3_typed": float(np.mean([r["recall3_typed"] for r in rs])),
                "recall3_spoken": float(np.mean([r["recall3_spoken"] for r in rs])),
                "provider": sorted({r["provider"] for r in rs}),
            }
    tag = "_".join(langs)
    (OUT / f"rows_{tag}.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    env.write_json(OUT / f"speech_{tag}.json", {"voices": VOICES, "snr_db": SNR_DB, "summary": summary,
                                               "meta": env.run_meta()})
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
