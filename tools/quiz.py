#!/usr/bin/env python3
"""Terminal quiz drill for the Security+ bank.

Examples (from repo root):
    python tools/quiz.py                    # 20 random questions, all domains
    python tools/quiz.py -n 90 --exam       # 90-question mock, exam-weighted, score /900
    python tools/quiz.py -d 5 -n 15         # Domain 5 only
    python tools/quiz.py -o 4.8 -o 4.9      # specific objectives
    python tools/quiz.py --scenario         # scenario questions only
    python tools/quiz.py --missed           # re-drill questions you got wrong before

Wrong answers are recorded in .quiz_history.json (git-ignored).
"""
from __future__ import annotations

import argparse
import json
import random
from pathlib import Path

from bank import DOMAINS, LETTERS, ROOT, load

HISTORY = ROOT / ".quiz_history.json"
EXAM_WEIGHTS = {"1": 0.12, "2": 0.22, "3": 0.18, "4": 0.28, "5": 0.20}


def load_history() -> dict:
    try:
        return json.loads(HISTORY.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return {"missed": {}, "sessions": []}


def pick_exam(qs, n):
    by_d = {d: [q for q in qs if q.domain == d] for d in DOMAINS}
    chosen = []
    for d, w in EXAM_WEIGHTS.items():
        chosen += random.sample(by_d[d], min(len(by_d[d]), round(n * w)))
    random.shuffle(chosen)
    return chosen[:n]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-n", type=int, default=20, help="number of questions")
    ap.add_argument("-d", "--domain", action="append", choices=list(DOMAINS))
    ap.add_argument("-o", "--objective", action="append")
    ap.add_argument("--scenario", action="store_true", help="scenario questions only")
    ap.add_argument("--missed", action="store_true", help="only questions missed before")
    ap.add_argument("--exam", action="store_true", help="exam-weighted mix by domain")
    args = ap.parse_args()

    hist = load_history()
    qs = load()
    if args.domain:
        qs = [q for q in qs if q.domain in args.domain]
    if args.objective:
        qs = [q for q in qs if q.objective in args.objective]
    if args.scenario:
        qs = [q for q in qs if q.kind == "Scenario"]
    if args.missed:
        qs = [q for q in qs if q.qid in hist["missed"]]
    if not qs:
        print("No questions match those filters.")
        return

    picked = pick_exam(qs, args.n) if args.exam else random.sample(qs, min(args.n, len(qs)))
    score, wrong = 0, []
    for i, q in enumerate(picked, 1):
        print(f"\n[{i}/{len(picked)}] {q.qid} · Obj {q.objective} · {q.kind}\n{q.stem}")
        for L, opt in zip(LETTERS, q.options):
            print(f"  {L}) {opt}")
        ans = None
        while ans not in {"A", "B", "C", "D", "Q"}:
            ans = input("Your answer (A-D, Q to quit): ").strip().upper()[:1]
        if ans == "Q":
            picked = picked[: i - 1]
            break
        if ans == q.answer:
            score += 1
            hist["missed"].pop(q.qid, None)
            print(f"  ✔ Correct. {q.why}")
        else:
            wrong.append(q)
            hist["missed"][q.qid] = hist["missed"].get(q.qid, 0) + 1
            print(f"  ✘ Answer: {q.answer}) {q.correct_text}\n    {q.why}")

    if picked:
        pct = 100 * score / len(picked)
        print(f"\nScore: {score}/{len(picked)} ({pct:.0f}%)", end="")
        if args.exam:
            print(f" ≈ {100 + 800 * score / len(picked):.0f}/900 (pass 750; scaled scoring is approximate)", end="")
        print()
        if wrong:
            print("Review objectives:", ", ".join(sorted({q.objective for q in wrong})))
        hist["sessions"].append({"n": len(picked), "score": score})
        HISTORY.write_text(json.dumps(hist, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
