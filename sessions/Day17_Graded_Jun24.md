# Day 17 Graded Results — June 24, 2026

## SCORE: 11 / 15 (73%)

| # | Your Answer | Correct | Result |
|---|-------------|---------|--------|
| Q1 | B | B | ✅ |
| Q2 | A | C | ❌ |
| Q3 | B | B | ✅ |
| Q4 | B | B | ✅ |
| Q5 | A | C | ❌ |
| Q6 | AC | AC | ✅ |
| Q7 | C | C | ✅ |
| Q8 | C | C | ✅ |
| Q9 | C | C | ✅ |
| Q10 | B | B | ✅ |
| Q11 | D | D | ✅ |
| Q12 | A | C | ❌ |
| Q13 | C | C | ✅ |
| Q14 | D | C | ❌ |
| Q15 | B | B | ✅ |

---

## WRONG ANSWER BREAKDOWNS

### ❌ Q2 — You chose A (Reflected XSS) | Correct: C (Stored XSS)

**Root cause:** You confused where the script lives.

**The rule:**
- **Stored XSS** = script is *saved to the server/database* and runs for **every user** who loads the page.
- **Reflected XSS** = script is in the *URL/request* and only runs when the *victim clicks a specific link*.

**The scenario says:** "A malicious script was stored in a product review field... every customer who views that product page..."

Two dead giveaways: (1) *stored in a field* → it's in the DB. (2) *every customer* → not one victim clicking a link. That's Stored XSS.

**Exam trap:** "Phishing email with a link" → Reflected. "Comment/post/review that runs for all visitors" → Stored. Burn this in.

---

### ❌ Q5 — You chose A (Integer overflow) | Correct: C (Stack-based buffer overflow)

**Root cause:** Mixing up overflow types.

**The key distinction:**
- **Buffer overflow** = writing *too many bytes* into a fixed-size memory buffer → overwrites adjacent memory → can redirect execution.
- **Integer overflow** = arithmetic wraps around the max value of an integer type (e.g., 255 + 1 = 0 in an 8-bit unsigned int). Doesn't involve writing to a string buffer at all.

**The scenario says:** "5,000-character string to a 256-byte input field... attacker redirects program execution to shellcode." 

That is the textbook definition of a **stack-based buffer overflow**. The shellcode execution clue is the giveaway — integer overflow doesn't let you redirect execution like that.

**Mnemonic:** Buffer overflow = data too big for the *bucket* (buffer). Integer overflow = number too big for the *counter*.

---

### ❌ Q12 — You chose A ($7,500) | Correct: C ($30,000)

**Root cause:** Got the ALE formula backwards.

**The formula is:**
```
ALE = SLE × ARO
ALE = $15,000 × 2 = $30,000
```

You likely divided instead of multiplied: $15,000 ÷ 2 = $7,500. That's wrong.

**Logic check:** If something costs $15,000 in damage and happens *twice* per year, the annual loss is *more* than $15,000, not less. $7,500 would mean it happens half a year — that's ARO = 0.5, not 2.

**Memory hook:**
- ARO > 1 → ALE is *bigger* than SLE (happens more than once a year)
- ARO < 1 → ALE is *smaller* than SLE (happens less than once a year)
- ARO = 0.5 means once every 2 years → ALE = $15,000 × 0.5 = $7,500

---

### ❌ Q14 — You chose D (Preservation of evidence) | Correct: C (Chain of custody / integrity verification)

**Root cause:** Close, but hashing has a *specific* forensic purpose.

**The distinction:**
- **Preservation of evidence** = the *act* of capturing and storing the evidence (taking the memory dump, the disk image). This happens *before* hashing.
- **Chain of custody / integrity verification** = hashing *proves* the evidence has not been altered since capture. If the hash matches later, the evidence is intact.

**The question asks what hashing *primarily supports*.** Taking the image preserves evidence. Hashing the image verifies its *integrity* and supports chain of custody documentation — anyone who later challenges the evidence can re-hash and confirm it's unchanged.

**Exam phrasing to watch:** "Hash values are taken immediately after collection" → always maps to **integrity/chain of custody**, not preservation. If you see "legal hold" = preventing destruction before litigation. If you see "order of volatility" = what to capture first (RAM before disk before logs).

---

## UPDATED DOMAIN PERFORMANCE ESTIMATES

| Domain | Before | After | Change |
|--------|--------|-------|--------|
| D1 — General Security Concepts | 50% | 52% | +2% (Q6, Q11, Q13, Q15 all correct) |
| D2 — Threats & Vulnerabilities | 86% | 84% | -2% (Q2 miss on XSS type, Q5 miss on overflow type) |
| D3 — Architecture | 83% | 83% | No change |
| D4 — Security Operations | 86% | 85% | -1% (Q14 chain of custody miss) |
| D5 — Program Management | 25% | 30% | +5% (Q11 policy correct; Q12 ALE still wrong) |

**Overall estimate: ~66–68%** (target is 75%+)

---

## FOCUS LIST FOR DAY 18 (Tomorrow — D5 + D1 Re-drill)

Tomorrow is your **mixed re-drill on D5 and D1** — the two weakest domains. Based on today's misses, prioritize:

1. **ALE/SLE/ARO formula** — drill 5–10 calculation problems until it's automatic. Remember: ALE = SLE × ARO, never divide.
2. **XSS type identification** — Stored vs Reflected vs DOM. The scenario language always tells you which one it is.
3. **Chain of custody vs. preservation of evidence** — two different concepts, often tested together.
4. **D5 overall** — still your weakest at ~30%. Tomorrow hits governance, compliance frameworks, and risk again.

---

## WHAT YOU'RE DOING RIGHT

- ✅ TOCTOU (Q4) — nailed it, no hesitation
- ✅ Error-based SQLi (Q7) — correctly identified from scenario clues
- ✅ Clickjacking vs CSRF (Q8) — this is a common trap and you got it
- ✅ Directory traversal (Q9) — correct
- ✅ OWASP #1 = Broken Access Control (Q10) — this is a frequently missed fact
- ✅ Honeyfile (Q13) — key deception tech distinction locked in
- ✅ Compensating control (Q15) — nailed the scenario framing

---

*Day 18 tomorrow: D5 + D1 targeted re-drill. This is your last focused domain session before the full mock exam on Day 20. Make D5 hurt less. 🎯*
