"""Builds team_review_sheet.csv: every generated advisory answer with its gold answer and the automatic (LLM judge)
correctness score, plus empty columns for the team's own score. Open in Excel; fill team_correct with 0, 0.5 or 1.

    python 03_rag/make_review_sheet.py      (from compare/)
"""
import csv
import json
from pathlib import Path

D = Path(__file__).resolve().parent
qs = {q["id"]: q for q in json.loads((D / "questions_curated.json").read_text(encoding="utf-8"))}
ans = {r["key"]: r["answer"] for r in map(json.loads, (D / "answers" / "answers.jsonl").read_text(encoding="utf-8").splitlines()) if r}
jud = {r["key"]: r for r in map(json.loads, (D / "answers" / "judgments.jsonl").read_text(encoding="utf-8").splitlines()) if r}
NAMES = {"L0": "No retrieval", "SK": "Dense RAG (Selva Kumar et al.)", "PQ": "PlantIQ"}
rows = []
for key in sorted(ans, key=lambda k: (k.split("|")[0], list(NAMES).index(k.split("|")[1]))):
    qid, sys_ = key.split("|")
    q, j = qs[qid], jud.get(key, {})
    rows.append({"key": key, "id": qid, "lang": q["lang"], "question": q["question"], "gold_answer": q["gold_answer"],
                 "system": NAMES[sys_], "answer": ans[key], "auto_correct": j.get("correct", ""),
                 "auto_note": j.get("note", ""), "team_correct": "", "team_note": ""})
out = D / "team_review_sheet.csv"
with out.open("w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print("wrote", out, len(rows), "rows")
