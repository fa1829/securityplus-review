# Security+ SY0-701 — Concept Review Repo

My personal review kit for **CompTIA Security+ SY0-701** (passed in 2026). I built it for retention after the exam, not cramming. The notes follow the official exam outline (5 domains, 28 objectives). The question bank leans toward the areas I actually got wrong during prep.

> **Exam version note:** SY0-701 retires in English on **June 11, 2027**. **SY0-801** (V8) launched on or around **Nov 17, 2026**. It has 27 objectives, adds AI-threat content and drops governance from 20% to 14%. My certification stays valid for 3 years from the date I passed, whichever version I took. If I ever use this repo for SY0-801, I should check the new objectives first. Most of the content still carries over, but the outline changed.

## What's inside

```
notes/                 Crisp notes per domain, organized by objective (1.1 … 5.6)
cheatsheets/
  my-confusing-pairs.md   Every pair I mixed up, with the date I slipped
  ports-protocols.md      Ports + insecure→secure protocol swaps
questions/
  src/d1..d5.txt          Source of truth for the bank (one question per line)
  D1..D5-questions.md     Generated banks with collapsible answers
  scenarios-all-domains.md  Scenario questions only
  answer-key.md, coverage.md
tools/
  build.py               Validates the bank + regenerates the Markdown
  quiz.py                Terminal quiz drill (filters, mock exam, missed-question replay)
sessions/              My original 22-day study sessions, graded mocks and tracker (Jun 2026)
resources/mine/        My own PDFs (deep study notes, prep report)
```

## Question bank at a glance

| Domain | Exam weight | Questions |
|---|---|---|
| 1 General Security Concepts | 12% | 60 |
| 2 Threats, Vulnerabilities & Mitigations | 22% | 110 |
| 3 Security Architecture | 18% | 90 |
| 4 Security Operations | 28% | 166 |
| 5 Program Management & Oversight | 20% | 116 |
| **Total** | | **542** (341 scenario-based) |

D4 and D5 are over-weighted on purpose. D4 is the biggest exam domain, and D5 was my weakest on the diagnostic (25%). Every objective has at least 7 questions; see `questions/coverage.md`.

## Using it

```bash
python tools/quiz.py                 # 20 random questions
python tools/quiz.py -n 90 --exam    # 90-question mock weighted like the real exam
python tools/quiz.py -d 5 -n 15      # one domain
python tools/quiz.py -o 4.8 -o 4.9   # specific objectives (IR + investigations)
python tools/quiz.py --scenario      # scenarios only
python tools/quiz.py --missed        # replay what I got wrong last time
```

Python 3.9+ with no dependencies. Wrong answers are saved to `.quiz_history.json` (git-ignored). A question leaves that list once I answer it correctly.

**Adding or fixing a question:** edit `questions/src/dN.txt`. Write the **correct answer first**. `build.py` shuffles the options in a fixed, repeatable way, so the answer letters stay balanced and stable. Then run `python tools/build.py` and commit the source and the generated files together.

## Honest limitations

- **These are my own practice questions, not real exam questions.** They test the objectives, but the real exam's wording and its performance-based questions (PBQs: firewall rule tables, log analysis, drag-and-drop) feel different. Use them to check concepts, not to predict a score.
- The `--exam` score out of 900 is a rough linear estimate. CompTIA's scaled scoring isn't public.
- The files in `sessions/` are the original prep notes, kept as they were, including two duplicate Day 9/11/13 versions. A few points there are simplified. Where they disagree with `notes/`, trust `notes/`.
- Third-party materials (Professor Messer notes, the purchased study notes, the practice-test PDF, the career PDF) are **not** in this repo. They're copyrighted, and the Messer notes cover the older SY0-501 exam. They stay in the parent study folder, and `.gitignore` keeps them out.

## Review loop I use

1. Read one objective in `notes/` (5 min).
2. `python tools/quiz.py -o <objective>`
3. Once a week: `--missed`, then a 30-question `--exam` mix.
4. Add any new confusion to `cheatsheets/my-confusing-pairs.md`.
