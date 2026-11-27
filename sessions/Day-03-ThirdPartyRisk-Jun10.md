# Day 3 of 22 — Third-Party Risk Management
**📅 June 10, 2026 | ⏳ 20 days until exam (June 30)**

---

## BRIEFING

### Why This Matters
Third-party risk is a core D5 topic and shows up constantly as "alphabet soup" agreement questions (SLA vs MOU vs BPA vs MSA vs NDA). The exam loves giving you a scenario and making you pick the *one* document type that fits. You're at 25% diagnostic on D5 — these distinctions are easy points once they're locked in.

---

## CORE CONCEPTS

### The Agreement Alphabet Soup

| Document | Full Name | What It Actually Does | Legally Binding? |
|----------|-----------|------------------------|-------------------|
| **SLA** | Service Level Agreement | Defines measurable performance targets — uptime %, response times, penalties for missing them | Yes |
| **MOU** | Memorandum of Understanding | Expresses mutual intent/goodwill between parties; informal "we agree to work together" | Usually no (or weak) |
| **MSA** | Master Service Agreement | Umbrella contract that sets the general terms (payment, dispute resolution, IP rights) governing *all future work* between two parties | Yes |
| **NDA** | Non-Disclosure Agreement | Protects confidential information shared between parties | Yes |
| **BPA** | Business Partnership Agreement | Defines ownership %, profit/loss sharing, responsibilities in a joint business venture | Yes |
| **SOW** | Statement of Work | Defines the specific deliverables, timeline, and scope for *one* project — usually issued *under* an MSA | Yes |

> **The trick:** Look for the *keyword* in the scenario.
> - Numbers, uptime %, penalties, response time → **SLA**
> - "Intend to," "agree to collaborate," handshake-level → **MOU**
> - "Governs all future contracts/projects" / umbrella → **MSA**
> - Confidentiality of shared data → **NDA**
> - Ownership, profit split, joint venture → **BPA**
> - "This specific project's deliverables and deadline" → **SOW**

---

### Supply Chain Risk

Supply chain risk = risk introduced by **anything outside your direct control** that your organization depends on.

| Type | Example |
|------|---------|
| **Hardware supply chain** | Counterfeit or tampered components installed before the device reaches you |
| **Software supply chain** | A trusted vendor's software update is compromised and pushed to all customers (think: SolarWinds-style attack) |
| **Service provider risk** | An MSP or cloud provider you rely on gets breached, and the breach cascades to you |
| **Vendor lock-in** | Risk of being unable to switch providers without major cost/disruption |

**Key exam phrase:** if a scenario says a *trusted vendor's update mechanism* was used to deliver malware → that's a **supply chain attack**, not a standard malware infection.

---

### Vendor Assessment & Lifecycle

Before signing with a vendor, organizations perform **due diligence**:
- Security questionnaires
- Financial stability checks
- Reviewing independent audit reports (e.g., SOC 2 Type II)
- Checking for **conflicts of interest**

Ongoing relationship includes:
- **Right-to-audit clause** — written into the contract, gives your org the legal right to audit the vendor's security controls
- **Vendor monitoring** — continuous performance tracking against the SLA
- **Offboarding** — revoking access, retrieving/destroying data when the relationship ends

> **Exam trap:** "Right-to-audit" is a *contractual clause*, not an action you take without permission. If a scenario asks how an org can verify a vendor's security *before signing*, the answer involves due diligence/questionnaires/SOC reports — not "perform a penetration test" (you can't pentest someone without authorization, even if you're a customer).

---

## MEMORY HOOKS / MNEMONICS

**SLA = "Sets Limits & Accountability"** — numbers + penalties = SLA. Always.

**MOU = "Mutual, Optional, Unenforceable"** (roughly) — think handshake, not handcuffs.

**MSA = "Master" = the umbrella.** Every individual project under it is a **SOW**.
→ MSA is the *contract about contracts*; SOW is *this specific job*.

**BPA = "Business Partners' Allocation"** — splits ownership/profit. If the scenario mentions a *joint venture* or *revenue sharing*, it's BPA.

**NDA = "No Disclosure Allowed"** — the simplest one, just confidentiality.

---

## EXAM TIPS

**Tip 1 — SLA vs MSA is the #1 confusion pair.**
SLA = the *performance metrics* (uptime, response time, penalties). MSA = the *overarching legal framework* that future SLAs and SOWs sit under. If the question gives you specific numbers (99.9% uptime, 4-hour response), it's SLA — even if the word "master" or "agreement" appears elsewhere in the question.

**Tip 2 — "Informal" and "no penalties" = MOU, every time.**
The exam often pairs MOU with phrases like "express their intent to," "in good faith," or "non-binding." If you see *any* enforceable penalty or financial term, it's NOT an MOU.

**Tip 3 — Supply chain attack scenarios disguise themselves as "the vendor got hacked."**
If the *vendor's product/update* is the delivery mechanism into YOUR network, it's a supply chain attack — even if your own systems were never directly targeted by the initial breach.

---

## PRACTICE TEST — 15 Questions

*Answer format: reply with "1-A, 2-B..." etc.*

---

**Q1.** A cloud hosting provider contractually guarantees 99.95% uptime and a 1-hour response time for critical outages, with service credits issued if these targets are missed. What type of document is this?

- A) MOU
- B) NDA
- C) SLA
- D) BPA

---

**Q2.** Two universities agree, in writing, to collaborate on a joint cybersecurity research initiative and share lab resources, but the document includes no financial penalties or legal enforcement mechanisms. What is this document?

- A) MOU
- B) MSA
- C) SOW
- D) SLA

---

**Q3.** A consulting firm signs an umbrella contract with a client that establishes payment terms, dispute resolution procedures, and intellectual property rights that will apply to every future project between the two companies. What is this document called?

- A) SLA
- B) MSA
- C) BPA
- D) NDA

---

**Q4.** Under the umbrella contract from Q3, the consulting firm receives a new document specifying the exact deliverables, timeline, and budget for an upcoming penetration test engagement. What is THIS document called?

- A) SOW
- B) MOU
- C) SLA
- D) BPA

---

**Q5.** Two companies are forming a joint venture and need a document that defines how ownership, profits, and losses will be split between them. What is this document?

- A) MSA
- B) BPA
- C) NDA
- D) SLA

---

**Q6.** Before sharing proprietary source code with a third-party contractor, a company requires the contractor to sign a document protecting the confidentiality of that information. What is this document?

- A) NDA
- B) MOU
- C) SLA
- D) MSA

---

**Q7.** A software company's automatic update server is compromised by attackers, who use it to push a malicious update to thousands of customers, including your organization. What type of attack is this?

- A) Watering hole attack
- B) Supply chain attack
- C) Pretexting attack
- D) Business email compromise

---

**Q8.** Before signing a contract with a new cloud vendor, a procurement team reviews the vendor's SOC 2 Type II report, completes a security questionnaire, and checks for conflicts of interest. What process is this?

- A) Vendor monitoring
- B) Penetration testing
- C) Vendor due diligence
- D) Right-to-audit

---

**Q9.** A contract includes a clause stating that the customer organization may, with notice, review the vendor's security controls and compliance documentation at any time during the contract term. What is this clause called?

- A) Right-to-audit clause
- B) Due diligence clause
- C) Service level clause
- D) Non-disclosure clause

---

**Q10.** *(Day 2 review — formulas)* A data center server is valued at $1,000,000. The exposure factor for a power surge event is 30%, and such surges occur on average once every 5 years (ARO = 0.2). What is the ALE?

- A) $300,000
- B) $60,000
- C) $200,000
- D) $30,000

---

**Q11.** *(Day 1 review)* A company publishes a document stating that all corporate laptops MUST use full-disk encryption with AES-256 — no exceptions. What type of document is this?

- A) Guideline
- B) Procedure
- C) Standard
- D) Policy

---

**Q12.** *(Persistent weak spot)* A security team embeds a fake AWS API key inside a configuration file on a developer workstation. If the key is ever used, an alert fires immediately. What is this fake credential called?

- A) Honeyfile
- B) Honeypot
- C) Honeytoken
- D) Honeynet

---

**Q13.** *(Persistent weak spot)* An attacker calls a company's help desk, claiming to be a traveling executive who urgently needs a password reset, and fabricates a detailed but false story about being locked out before a major presentation. Which term BEST describes the *technique* (the false scenario itself), as distinct from the communication channel used?

- A) Vishing
- B) Smishing
- C) Pretexting
- D) Whaling

---

**Q14.** *(Persistent weak spot)* An online retailer that processes and stores customer credit card numbers must comply with a security standard set by the major card brands (Visa, Mastercard, etc.) covering encryption, network segmentation, and access control for cardholder data. Which framework applies?

- A) GDPR
- B) HIPAA
- C) PCI DSS
- D) SOX

---

**Q15.** A manufacturing company decides to purchase its critical safety-system components only from a small, vetted list of approved suppliers, and requires those suppliers to undergo annual security audits. What type of risk is this practice primarily intended to reduce?

- A) Insider threat risk
- B) Supply chain risk
- C) Residual risk
- D) Risk appetite

---

## HOW TO SUBMIT

**Reply with your answers in format:** `1-A, 2-C, 3-B...` (all 15)

I'll grade you, explain every wrong answer with root cause, and update your D5 score estimate.

---
*Day 3 of 22 | Generated: June 10, 2026*
