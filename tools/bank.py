"""Shared loader for the question bank.

Source format (questions/src/d*.txt), one question per line:
    objective|type|stem|CORRECT|wrong|wrong|wrong|explanation
type: M = concept MCQ, S = scenario-based.
The correct answer is always written first in the source; options are
shuffled deterministically (seeded by the question ID) so the letter of
the correct answer is spread evenly and stays stable between builds.
"""
from __future__ import annotations

import hashlib
import random
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "questions" / "src"
LETTERS = "ABCD"

DOMAINS = {
    "1": "General Security Concepts",
    "2": "Threats, Vulnerabilities, and Mitigations",
    "3": "Security Architecture",
    "4": "Security Operations",
    "5": "Security Program Management and Oversight",
}


@dataclass
class Question:
    qid: str
    domain: str
    objective: str
    kind: str  # "MCQ" or "Scenario"
    stem: str
    options: list[str]
    answer: str  # letter
    why: str

    @property
    def correct_text(self) -> str:
        return self.options[LETTERS.index(self.answer)]


def load() -> list[Question]:
    questions: list[Question] = []
    for path in sorted(SRC.glob("d*.txt")):
        domain = path.stem[1:]
        n = 0
        for line_no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            parts = [p.strip() for p in line.split("|")]
            if len(parts) != 8:
                raise ValueError(f"{path.name}:{line_no}: expected 8 fields, got {len(parts)}")
            obj, kind, stem, correct, *wrong, why = parts
            if not obj.startswith(domain + "."):
                raise ValueError(f"{path.name}:{line_no}: objective {obj} not in domain {domain}")
            n += 1
            qid = f"D{domain}-{n:03d}"
            opts = [correct, *wrong]
            seed = int(hashlib.sha256(qid.encode()).hexdigest(), 16)
            random.Random(seed).shuffle(opts)
            questions.append(
                Question(
                    qid=qid,
                    domain=domain,
                    objective=obj,
                    kind="Scenario" if kind == "S" else "MCQ",
                    stem=stem,
                    options=opts,
                    answer=LETTERS[opts.index(correct)],
                    why=why,
                )
            )
    return questions
