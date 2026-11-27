#!/usr/bin/env python3
"""Validate the question bank and regenerate the Markdown files in questions/.

Run from the repo root:  python tools/build.py
"""
from __future__ import annotations

import collections
import sys

from bank import DOMAINS, LETTERS, ROOT, load

OUT = ROOT / "questions"


def render(q, number: int | None = None) -> str:
    label = number if number is not None else q.qid
    lines = [f"### {label}. `{q.qid}` · Obj {q.objective} · {q.kind}", "", q.stem, ""]
    lines += [f"- **{L})** {opt}" for L, opt in zip(LETTERS, q.options)]
    lines += ["", "<details><summary>Answer</summary>", "",
              f"**{q.answer}) {q.correct_text}** — {q.why}", "", "</details>", ""]
    return "\n".join(lines)


def validate(qs) -> list[str]:
    errors = []
    stems = collections.Counter(q.stem.lower() for q in qs)
    errors += [f"duplicate stem: {s}" for s, c in stems.items() if c > 1]
    for q in qs:
        if len(set(o.lower() for o in q.options)) != 4:
            errors.append(f"{q.qid}: duplicate options")
        if not q.why:
            errors.append(f"{q.qid}: missing explanation")
    return errors


def main() -> int:
    qs = load()
    errors = validate(qs)
    if errors:
        print("\n".join(errors))
        return 1

    by_domain = collections.defaultdict(list)
    for q in qs:
        by_domain[q.domain].append(q)

    for d, items in by_domain.items():
        n_s = sum(q.kind == "Scenario" for q in items)
        head = [f"# Domain {d} — {DOMAINS[d]}", "",
                f"{len(items)} questions ({n_s} scenario, {len(items) - n_s} concept). "
                "Answers are collapsed — click **Answer** to reveal.", ""]
        body = [render(q, i) for i, q in enumerate(items, 1)]
        (OUT / f"D{d}-questions.md").write_text("\n".join(head + body), encoding="utf-8")

    scen = [q for q in qs if q.kind == "Scenario"]
    head = ["# Scenario-Based Questions (all domains)", "",
            f"{len(scen)} scenario questions pulled from every domain bank.", ""]
    (OUT / "scenarios-all-domains.md").write_text(
        "\n".join(head + [render(q, i) for i, q in enumerate(scen, 1)]), encoding="utf-8")

    key = ["# Answer Key", "", "| ID | Obj | Type | Answer | Correct option |", "|---|---|---|---|---|"]
    key += [f"| {q.qid} | {q.objective} | {q.kind} | {q.answer} | {q.correct_text} |" for q in qs]
    (OUT / "answer-key.md").write_text("\n".join(key) + "\n", encoding="utf-8")

    # Coverage summary
    per_obj = collections.Counter(q.objective for q in qs)
    dist = collections.Counter(q.answer for q in qs)
    cov = ["# Coverage", "", f"**Total: {len(qs)} questions** · scenario: {len(scen)} · "
           f"answer letters: " + ", ".join(f"{L}={dist[L]}" for L in LETTERS), "",
           "| Objective | Questions |", "|---|---|"]
    cov += [f"| {o} | {per_obj[o]} |" for o in sorted(per_obj, key=lambda s: tuple(map(int, s.split("."))))]
    (OUT / "coverage.md").write_text("\n".join(cov) + "\n", encoding="utf-8")

    print(f"OK: {len(qs)} questions, {len(scen)} scenario, letters {dict(dist)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
