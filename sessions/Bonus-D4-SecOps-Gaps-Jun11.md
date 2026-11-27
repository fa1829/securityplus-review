# Bonus Session — D4 Security Operations Gap Topics
**📅 June 11, 2026 | ⏳ 19 days until exam (June 30)**

D4 is **28% of the exam — the single highest-weighted domain.** The curriculum map covers Incident Response, Forensics, SIEM/SOAR/EDR/XDR, and Vulnerability Management — but the official objectives also call out several topics not yet hit directly. This session fills those gaps:

- **IAM**: provisioning/deprovisioning, SSO, MFA, privileged access management (PAM)
- **Automation & orchestration**: use cases, benefits, risks
- **Asset management**: acquisition → assignment → monitoring → disposal
- **Computing resources**: secure baselines, hardening, mobile solutions (BYOD/COPE/CYOD), sandboxing
- **DLP & NAC**

---

## BRIEFING

### Identity and Access Management (IAM)

| Concept | What It Is |
|---------|-----------|
| **Provisioning** | Creating accounts + assigning correct access when a user joins or changes roles |
| **Deprovisioning** | Disabling/removing access immediately when a user leaves — #1 source of "orphaned account" exam scenarios |
| **SSO (Single Sign-On)** | One set of credentials grants access to multiple systems (SAML/OAuth/OIDC under the hood) — a **convenience/efficiency** control |
| **MFA (Multifactor Authentication)** | Requires 2+ proof types from *different categories* — a **security** control |
| **PAM (Privileged Access Management)** | Vaults admin credentials, enforces **just-in-time** access, **rotates** passwords automatically, **records** privileged sessions |

**MFA Factor Categories (memorize all 5):**
1. Something you **know** (password, PIN)
2. Something you **have** (token, smart card, phone)
3. Something you **are** (fingerprint, face — biometric)
4. Some**where** you are (geolocation/geofencing)
5. Something you **do** (behavioral biometrics — typing rhythm, gait)

> **Exam trap:** Password + PIN = only ONE factor (both "something you know"). True MFA needs factors from *different* categories.

> **SSO ≠ weaker security automatically.** SSO is about convenience and reduced password fatigue. The exam sometimes frames SSO negatively ("if compromised, attacker gets access to everything") — that's the *risk* of SSO, but SSO + MFA together is standard best practice, not a contradiction.

---

### Automation & Orchestration

**Use cases:** user provisioning, ticket creation, enforcing secure configurations, integrating disparate security tools, application security testing in CI/CD pipelines.

**Benefits:**
- Efficiency / time savings
- Enforces baselines consistently (no human skipping steps)
- Scales security operations without scaling headcount ("workforce multiplier")
- Faster reaction time to threats
- Reduces staff burnout on repetitive tasks (helps retention)

**Risks/considerations:**
- **Single point of failure** — one misconfigured automation script can break/misconfigure everything it touches, everywhere, instantly
- Complexity and technical debt
- Cost of initial setup
- Ongoing supportability (someone has to maintain the scripts)

> **Exam trap:** A question describing automation gone wrong across an *entire* environment at once is testing **"single point of failure,"** not "human error" — automation removes the human from the loop.

---

### Asset Management Lifecycle

| Stage | What Happens |
|-------|-------------|
| **Acquisition** | Procurement, vetting suppliers (ties into supply chain risk) |
| **Assignment/Accounting** | Track ownership, classification, location |
| **Monitoring** | Inventory tracking — know what's on your network |
| **Disposal** | **Sanitization** (wiping/degaussing/shredding) + **certificate of destruction** for compliance proof |

> **Exam trap:** "Decommissioned drives must be destroyed and documented" → look for **sanitization** + **certificate of destruction**, not just "delete files."

---

### Computing Resources: Hardening & Mobile

**Secure baseline** = a standardized, hardened configuration applied to all systems of a type *before* deployment (image, GPO, config script).

**Hardening targets:** mobile devices, workstations, switches/routers, cloud infrastructure, servers, ICS/SCADA, embedded systems, IoT.

**Mobile deployment models:**

| Model | Who Owns Device | Personal Use? |
|-------|------------------|----------------|
| **BYOD** (Bring Your Own Device) | Employee | Yes — company manages a work container only |
| **COPE** (Corporate-Owned, Personally Enabled) | Company | Yes — company owns it but allows personal use |
| **CYOD** (Choose Your Own Device) | Company | Limited — employee picks from approved company-owned models |

**Sandboxing** = running suspicious code/files in an isolated environment to observe behavior without risking production systems.

---

### DLP vs. NAC

| Tool | Stops What | How |
|------|-----------|-----|
| **DLP (Data Loss Prevention)** | Sensitive **data** from leaving the org | Pattern-matching (SSNs, credit cards), blocking emails/USB transfers/uploads |
| **NAC (Network Access Control)** | Non-compliant **devices** from connecting | Checks posture (AV updated, patched) before granting full network access; quarantines failures to a remediation VLAN |

**Memory hook:** DLP = **D**ata leaving. NAC = **N**ode (device) connecting.

---

## EXAM TIPS

**Tip 1 — "Immediately revoke access upon termination" = deprovisioning, every time.** This is one of the most-tested IAM scenarios and the answer is almost never "disable MFA" or "change password" — it's full account deprovisioning.

**Tip 2 — If a scenario shows ONE failure cascading instantly across the ENTIRE environment, think automation/orchestration "single point of failure," not "insider threat" or "misconfiguration" alone.**

**Tip 3 — BYOD/COPE/CYOD questions hinge on ownership.** "Employee's personal phone, IT only manages work apps" = BYOD. "Company-issued phone, personal use allowed" = COPE. "Company-owned, but employee picked the model from a list" = CYOD.

---

## PRACTICE TEST — 15 Questions

*Answer format: reply with "1-A, 2-B..." etc.*

---

**Q1.** An organization implements a system where employees authenticate once and gain access to email, the CRM, and the HR portal without re-entering credentials. What is this called?

- A) MFA
- B) SSO
- C) PAM
- D) NAC

---

**Q2.** A login system requires a password and a 4-digit PIN. A security analyst notes this does NOT qualify as true multifactor authentication. Why?

- A) PINs are too short to count as a factor
- B) Both are "something you know" — same category
- C) MFA requires biometrics
- D) Passwords cannot be combined with PINs

---

**Q3.** Administrator credentials for critical servers are stored in a vault, automatically rotated, and all admin sessions are recorded for review. What is this an example of?

- A) SSO
- B) NAC
- C) PAM
- D) DLP

---

**Q4.** An employee resigns on a Friday. According to best practice, what should happen to their accounts and access by end of day?

- A) Passwords should be changed only
- B) Accounts should be deprovisioned
- C) MFA should be disabled
- D) Accounts should be archived for 90 days before action

---

**Q5.** A security team scripts the automatic creation of user accounts, group memberships, and software access whenever HR submits a new-hire form. This is an example of which automation use case?

- A) Sandboxing
- B) User provisioning
- C) Asset disposal
- D) Threat hunting

---

**Q6.** A misconfigured orchestration platform pushes an incorrect firewall rule to every site in the company simultaneously, causing a global outage. What risk of automation does this illustrate?

- A) Technical debt
- B) Single point of failure
- C) Insider threat
- D) Shadow IT

---

**Q7.** A company decommissions old hard drives. Compliance requires the drives be wiped using an approved method and that documentation be issued proving the data is unrecoverable. What two things does this scenario describe?

- A) Asset acquisition and provisioning
- B) Sanitization and certificate of destruction
- C) Hardening and secure baseline
- D) NAC quarantine and remediation

---

**Q8.** Before deploying new laptops, IT applies a standardized, pre-hardened configuration image to every device. What is this standardized configuration called?

- A) Secure baseline
- B) Sandboxing
- C) Asset register
- D) Right-to-audit

---

**Q9.** Employees use their personal smartphones for work email, but IT can only manage and wipe a separate "work profile" container — the rest of the phone remains untouched. What deployment model is this?

- A) COPE
- B) CYOD
- C) BYOD
- D) MDM-only

---

**Q10.** A device attempting to connect to the corporate network is checked for up-to-date antivirus signatures and OS patches. If it fails the check, it is placed in a restricted VLAN with access only to remediation servers. What technology is this?

- A) DLP
- B) NAC
- C) PAM
- D) SSO

---

**Q11.** *(Day 3 review)* A consulting firm receives a document specifying the exact deliverables, timeline, and budget for a single upcoming project — issued under their existing master contract. What is this document?

- A) SLA
- B) MSA
- C) SOW
- D) BPA

---

**Q12.** *(Persistent watch item)* A security team places a fake document titled "2026_Executive_Bonuses.xlsx" on a file share to detect unauthorized access. What is this called?

- A) Honeytoken
- B) Honeypot
- C) Honeyfile
- D) Honeynet

---

**Q13.** *(Persistent weak spot)* An attacker sends a text message claiming to be from the user's bank, asking them to call a number to "verify a suspicious charge." When the user calls, the attacker uses a fabricated story to extract the user's account PIN. Which term describes the *initial delivery channel*?

- A) Vishing
- B) Smishing
- C) Pretexting
- D) Whaling

---

**Q14.** *(Day 1/4 review)* A healthcare provider implements specific administrative, physical, and technical safeguards to protect patient medical records, as required by U.S. federal law. Which framework is this?

- A) PCI DSS
- B) GDPR
- C) HIPAA
- D) SOX

---

**Q15.** *(Day 2 review — formula)* A company's financial database is valued at $2,000,000. A ransomware attack has an exposure factor of 40% and an ARO of 0.5. What is the ALE?

- A) $800,000
- B) $400,000
- C) $1,000,000
- D) $200,000

---

## HOW TO SUBMIT

**Reply with your answers in format:** `1-A, 2-C, 3-B...` (all 15)

I'll grade you, explain every wrong answer, and roll the results into your D4 performance estimate.

---
*Bonus D4 Gap Session | Generated: June 11, 2026*
