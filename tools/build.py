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


NOTE_FILES = {
    "1": "notes/D1-General-Security-Concepts.md",
    "2": "notes/D2-Threats-Vulnerabilities-Mitigations.md",
    "3": "notes/D3-Security-Architecture.md",
    "4": "notes/D4-Security-Operations.md",
    "5": "notes/D5-Program-Management-Oversight.md",
}
WEIGHTS = {"1": "12%", "2": "22%", "3": "18%", "4": "28%", "5": "20%"}


def obj_link(obj: str) -> str:
    d = obj.split(".")[0]
    return f"[{obj}]({NOTE_FILES[d]}#obj-{obj.replace('.', '-')})"


def replace_block(text: str, name: str, body: str) -> str:
    start, end = f"<!-- {name}:START -->", f"<!-- {name}:END -->"
    a, b = text.index(start) + len(start), text.index(end)
    return text[:a] + "\n" + body.rstrip() + "\n" + text[b:]


def update_readme(by_domain) -> None:
    import re
    toc = []
    for d, path in NOTE_FILES.items():
        n = len(by_domain[d])
        toc.append(f"**[Domain {d} — {DOMAINS[d]}]({path})** ({WEIGHTS[d]}) · "
                   f"[{n} questions](questions/D{d}-questions.md)\n")
        text = (ROOT / path).read_text(encoding="utf-8")
        for obj, title in re.findall(r"^## (\d\.\d) (.+)$", text, re.M):
            toc.append(f"- {obj_link(obj)} {title.replace('⚠️', '').strip()}")
        toc.append("")
    rows = ["| Acronym | Stands for | Short explanation | Obj |", "|---|---|---|---|"]
    entries = []
    for line in (ROOT / "tools" / "glossary.txt").read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            acr, full, expl, obj = [p.strip() for p in line.split("|")]
            entries.append((acr, full, expl, obj))
    entries.sort(key=lambda e: ("~" if e[0][0].isdigit() else "") + e[0].upper())
    rows += [f"| **{a}** | {f} | {e} | {obj_link(o)} |" for a, f, e, o in entries]
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    text = replace_block(text, "TOC", "\n".join(toc))
    text = replace_block(text, "GLOSSARY", f"{len(entries)} terms.\n\n" + "\n".join(rows))
    readme.write_text(text, encoding="utf-8")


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

    update_readme(by_domain)
    print(f"OK: {len(qs)} questions, {len(scen)} scenario, letters {dict(dist)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
