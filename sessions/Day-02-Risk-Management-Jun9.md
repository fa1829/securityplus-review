# Day 2 of 22 — Risk Management
**📅 June 9, 2026 | ⏳ 21 days until exam (June 30)**

---

## BRIEFING

### Why This Matters
Risk Management is a *heavy* D5 topic. Expect 3–5 questions directly on formulas or risk response strategy. You scored 25% on D5 — this session fixes a major gap.

---

## CORE CONCEPTS

### The Risk Formulas (MUST memorize)

| Term | Formula | Plain English |
|------|---------|---------------|
| **SLE** (Single Loss Expectancy) | Asset Value × Exposure Factor | How much you lose *per incident* |
| **ARO** (Annualized Rate of Occurrence) | # of times the event happens per year | Frequency of the threat |
| **ALE** (Annualized Loss Expectancy) | SLE × ARO | Expected annual loss from this risk |

**Example:** Server worth $200,000. A flood has a 25% chance of destroying it (EF = 0.25). Floods happen once every 2 years (ARO = 0.5).
- SLE = $200,000 × 0.25 = **$50,000**
- ALE = $50,000 × 0.5 = **$25,000/year**

**If a control costs less than the ALE, it's worth implementing.**

---

### Risk Types

| Risk Type | Definition |
|-----------|-----------|
| **Inherent Risk** | Risk *before* any controls are applied |
| **Residual Risk** | Risk *remaining after* controls are applied |
| **Risk Appetite** | How much risk the org is *willing to accept* |
| **Risk Tolerance** | The *acceptable variance* around risk appetite (the buffer) |
| **Risk Threshold** | The point at which risk becomes *unacceptable* |

> **Exam trap:** Risk appetite vs. risk tolerance. Appetite = strategic willingness ("we'll accept up to X"). Tolerance = operational variance ("but we'll allow ±Y from that"). Think: appetite is the budget, tolerance is how much you can go over.

---

### The 4 Risk Responses

| Response | When to Use | Key Signal Word |
|----------|------------|-----------------|
| **Avoid** | Stop the activity causing the risk entirely | "discontinue", "stop doing X" |
| **Accept** | Risk is low enough / too costly to mitigate | "acknowledge", "do nothing", "within appetite" |
| **Transfer** | Shift financial impact to a third party | "insurance", "outsource", "contract" |
| **Mitigate** | Reduce likelihood or impact with a control | "implement", "deploy", "patch" |

**Special case — Transference:** Buying cyber insurance = transfer. Outsourcing to an MSP = transfer of *operational* risk (not all risk).

**Acceptance sub-types (bonus):**
- **Passive acceptance** = acknowledge and move on
- **Active acceptance** = contingency fund set aside

---

### Qualitative vs. Quantitative Risk Assessment

| Type | How | Output |
|------|-----|--------|
| **Quantitative** | Uses numbers: SLE, ALE, ARO | Dollar amounts, percentages |
| **Qualitative** | Uses judgment: High/Medium/Low, risk matrices | Descriptive ratings |

Most orgs use **both**. CompTIA tests whether you know which formula goes with quantitative.

---

### Risk Register
A document that tracks:
- **Risk description**
- **Likelihood** and **impact** ratings
- **Risk owner** (who is accountable)
- **Mitigation status**
- **Residual risk**

---

## MEMORY HOOKS / MNEMONICS

**SLE → ALE:** "Single event cost × how often = Annual cost"  
→ **"S**tep **1**, **A**dd **O**ccurrences" = SLE × ARO = ALE

**4 Risk Responses — "AATM":**  
→ **A**void, **A**ccept, **T**ransfer, **M**itigate  
→ "**A**ll **A**nswers **T**o **M**anagement"

**Inherent vs. Residual:**  
→ Inherent = *Innocent* (before any controls touch it)  
→ Residual = *Remainder* (what's left after controls)

---

## EXAM TIPS

**Tip 1 — Formula questions always give you the formula components.**  
If the question says "asset value is $500K, exposure factor is 40%, floods happen twice a year" → they want ALE. Do SLE first ($500K × 0.40 = $200K), then × ARO (2) = $400K. Don't skip steps.

**Tip 2 — "The organization purchased cyber insurance" = Transfer, not Mitigate.**  
Transfer doesn't *reduce* the risk — it shifts the *financial consequence*. The threat still exists. Mitigate = you actually reduce likelihood or impact with a control.

**Tip 3 — Watch for "residual risk" questions disguised as scenarios.**  
"After implementing a firewall and IDS, some risk remains. What is this called?" → Residual risk. Not inherent (that's pre-control), not secondary risk (that's a new risk *caused by* a response).

---

## PRACTICE TEST — 15 Questions

*Answer format: reply with "1-A, 2-B..." etc.*

---

**Q1.** An organization's web server is valued at $400,000. The exposure factor for a DDoS attack is 50%, and the ARO is 2. What is the ALE?

- A) $200,000
- B) $400,000
- C) $100,000
- D) $800,000

---

**Q2.** A security manager calculates that even after deploying a new IDS and firewall, a 5% chance of a data breach still exists. What term describes this remaining 5% risk?

- A) Inherent risk
- B) Risk appetite
- C) Residual risk
- D) Secondary risk

---

**Q3.** A company decides to purchase cyber liability insurance to cover losses from ransomware attacks. Which risk response is being used?

- A) Mitigate
- B) Avoid
- C) Accept
- D) Transfer

---

**Q4.** An organization shuts down its customer-facing FTP server because it cannot be secured adequately. Which risk response strategy is this?

- A) Mitigate
- B) Transfer
- C) Avoid
- D) Accept

---

**Q5.** During a risk assessment, analysts use a 5×5 matrix with High/Medium/Low ratings instead of dollar values. What type of risk assessment is this?

- A) Quantitative
- B) Qualitative
- C) Monte Carlo analysis
- D) Annualized assessment

---

**Q6.** A risk register entry shows: likelihood = 3, impact = 4, owner = IT Director, status = "firewall deployed." What does the risk register entry track that is *most unique* compared to a general log?

- A) The asset value
- B) The risk owner and mitigation status
- C) The SLE formula
- D) The threat actor's identity

---

**Q7.** An asset is worth $300,000. The exposure factor is 25%. How much would a single incident cost?

- A) $75,000
- B) $300,000
- C) $25,000
- D) $100,000

---

**Q8.** A CISO states: "We are willing to tolerate up to $500,000 in annual cyber losses before we act." This most closely describes:

- A) Risk tolerance
- B) Residual risk
- C) Risk appetite
- D) ALE threshold

---

**Q9.** A company outsources its payroll processing to a third-party vendor to reduce internal burden and exposure. What risk response does this *primarily* represent?

- A) Avoidance
- B) Acceptance
- C) Mitigation
- D) Transference

---

**Q10.** A security analyst completes a risk assessment and finds a threat with SLE = $10,000 and ARO = 0.1. A proposed control costs $5,000/year. Should the organization implement it?

- A) Yes, because the ALE ($1,000) exceeds the control cost
- B) No, because the control cost ($5,000) exceeds the ALE ($1,000)
- C) Yes, because the SLE is high
- D) No, because ARO is too low to matter

---

**Q11.** *(Confusion zone — from Day 1 review)* Which document is **mandatory** and defines the minimum required security configuration for all laptops?

- A) Policy
- B) Procedure
- C) Guideline
- D) Standard

---

**Q12.** A company signs an agreement with a vendor that defines uptime guarantees, response times, and penalties for non-compliance. What type of document is this?

- A) MOU
- B) BPA
- C) SLA
- D) NDA

---

**Q13.** After deploying a patch, a new vulnerability is introduced in a previously secure system. What is the risk introduced by the remediation action called?

- A) Residual risk
- B) Inherent risk
- C) Secondary risk
- D) Accepted risk

---

**Q14.** An analyst places a honeypot on the network and notices attacker behavior. Later, a realistic-looking fake spreadsheet labeled "Employee Salaries" is placed in a file share to detect insider threats. What is the *spreadsheet* called?

- A) Honeypot
- B) Honeynet
- C) Honeyfile
- D) Canary token

---

**Q15.** A threat actor calls an employee impersonating the CEO and requests an urgent wire transfer. The attacker crafted a false but believable scenario to manipulate the target. What attack technique was used?

- A) Vishing
- B) Pretexting
- C) Phishing
- D) Whaling

---

## HOW TO SUBMIT

**Reply with your answers in format:** `1-A, 2-C, 3-B...` (all 15)

I'll grade you, explain every wrong answer with root cause, and estimate your updated D5 score.

---
*Day 2 of 22 | Generated: June 9, 2026*
