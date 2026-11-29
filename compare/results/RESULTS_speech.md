# Speech recognition (Module 3 voice input)

Script: `compare/06_speech/speech_bench.py`. Raw rows: `results/speech/rows_en_kn.json`; summary:
`results/speech/speech_en_kn.json`. Run on 2026-11-30, RTX 3070 Laptop GPU.

- Test set: the 75 advisory questions (54 English, 21 Kannada) from `03_rag/questions_curated.json`.
- Audio: Microsoft Edge neural TTS, two Indian voices per language (en-IN Neerja, Prabhat; kn-IN Sapna, Gagan), so
  108 English and 42 Kannada clips. Each clip also tested with white noise at 10 dB SNR.
- Recogniser: the app's `SpeechToText` (backend/app/services/voice.py) with cloud fallbacks off: Svarah Indian-English
  Whisper for English, IndicConformer-600M for Kannada.
- Retrieval: PlantIQ `search()` on the transcript vs. on the typed question, language router offline in both.

| Input | Clips | WER | CER | Median ms | Recall@3 typed | Recall@3 spoken |
|---|---|---|---|---|---|---|
| English, clean | 108 | 8.6% | 3.6% | 261 | 0.852 | 0.824 |
| English, 10 dB | 108 | 11.0% | 5.3% | 266 | 0.852 | 0.796 |
| Kannada, clean | 42 | 9.9% | 2.4% | 384 | 0.619 | 0.595 |
| Kannada, 10 dB | 42 | 12.4% | 3.3% | 508 | 0.619 | 0.548 |

Most English errors are agricultural terms ("Cercospora" -> "sir kuspora", "white stem borer" -> "whites tempura",
"Bordeaux" -> "bordo"). Caveat: synthetic voices are cleaner than growers' phone recordings, so field error rates are
likely higher. Kannada Recall@3 is lower than in RESULTS_rag.md because the language router is off here.
