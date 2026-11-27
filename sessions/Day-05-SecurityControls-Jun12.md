# Day 5 of 22 — Security Controls: Types & Categories
**📅 June 12, 2026 | ⏳ 18 days until exam (June 30)**

Domain: **D1 General Security (your weakest domain — diagnostic 50%)**

---

## BRIEFING

CompTIA splits "controls" along two independent axes. Every control has a **category** (where it lives / who implements it) AND a **type** (what it's trying to do). Exam questions almost always ask you to identify one or both from a scenario.

### The 4 Control Categories — "where/who"

| Category | Definition | Examples |
|---|---|---|
| **Technical** | Implemented via technology/systems | Firewalls, encryption, ACLs, IDS/IPS, MFA |
| **Managerial** | Governance/oversight decisions made by management | Risk assessments, policies, security planning |
| **Operational** | Implemented day-to-day by *people* (not pure tech) | Awareness training, incident response procedures, guard rotations |
| **Physical** | Tangible, real-world barriers | Locks, fences, badges, cameras, mantraps, lighting, guards at a door |

> **Note:** A guard checking badges is **Physical**, not Operational — CompTIA groups all tangible/real-world security measures (including the people performing physical checks) under Physical.

### The 6 Control Types — "what it does"

| Type | Definition | Examples |
|---|---|---|
| **Preventive** | Stops the action before it happens | Firewalls, locks, encryption, MFA, ACLs |
| **Deterrent** | Discourages an attempt but doesn't physically stop it | Warning signs, visible cameras, login banners |
| **Detective** | Identifies/alerts that something happened or is happening | IDS, SIEM alerts, log review, audits, motion sensors |
| **Corrective** | Fixes/restores AFTER an incident | Restoring from backup, patching post-breach, IPS dynamically blocking |
| **Compensating** | An alternative/substitute when the primary control isn't feasible | Extra monitoring + segmentation for a legacy system that can't be patched |
| **Directive** | Tells people what TO DO (policy/process-based) | Acceptable Use Policy, mandatory security training, SOPs |

---

### THE EXAM-TRAP PAIR: Compensating vs. Directive

This is the #1 mix-up for this topic.

- **Compensating** = a **technical/procedural substitute** for a control you *can't* implement. It fills a *gap*. ("Can't patch the system → isolate it + add monitoring instead.")
- **Directive** = a **policy/instruction** that tells people the expected behavior. It doesn't fix a gap — it *sets a rule*. ("Employees must not install unauthorized software.")

**Memory hook:** *Directive = DIRECTions (tells humans what to do). Compensating = COMPensates for a missing control (technical workaround).*

### Other commonly confused pairs in this topic

- **Deterrent vs. Preventive** — Deterrent *discourages* (a sign, a visible camera); Preventive *physically blocks* (a locked door, a firewall rule). A camera that records but doesn't stop anyone = deterrent/detective, NOT preventive.
- **Detective vs. Corrective** — Detective *finds out*; Corrective *fixes it afterward*. "IDS alerts the SOC" = detective. "Team restores from backup after the alert" = corrective.

---

## EXAM TIPS

1. **Two-part questions are common.** A scenario may ask for BOTH category AND type ("Technical/Preventive", "Operational/Directive"). Read the full answer choice — don't just match the first word.

2. **"Policy says employees must..." = Directive, every time** — even if the policy doesn't technically stop the bad action from happening. The exam tests whether you know policy-based controls are still controls.

3. **If a control fills in for one that "can't be done" (legacy system, vendor won't patch, etc.) → Compensating.** Look for language like "instead," "as an alternative," or "cannot be patched, so..."

---

## PRACTICE TEST — 15 Questions

*Answer format: reply with "1-A, 2-B..." etc.*

---

**Q1.** A company requires all employees to complete annual security awareness training, as outlined in its security policy. What category and type of control is this?

- A) Managerial/Detective
- B) Technical/Preventive
- C) Operational/Directive
- D) Physical/Corrective

---

**Q2.** A legacy application server cannot be patched due to vendor constraints, so the security team places it on an isolated VLAN with additional logging and monitoring. What type of control is this?

- A) Compensating
- B) Corrective
- C) Detective
- D) Directive

---

**Q3.** Signs posted at a data center entrance read "Restricted Area — Video Surveillance in Use," intended to discourage unauthorized entry attempts. What control type is this?

- A) Preventive
- B) Detective
- C) Compensating
- D) Deterrent

---

**Q4.** Security guards verify employee ID badges before allowing entry into a server room. What control category is this?

- A) Technical
- B) Physical
- C) Managerial
- D) Operational

---

**Q5.** An organization's Acceptable Use Policy states that employees must not install unauthorized software on company devices. Even though the policy itself cannot technically prevent installation, what TYPE of control is the policy itself?

- A) Directive
- B) Preventive
- C) Detective
- D) Compensating

---

**Q6.** After a malware infection is confirmed on a workstation, the security team wipes the device and restores it from a known-clean backup image. What control type is being applied?

- A) Detective
- B) Compensating
- C) Corrective
- D) Deterrent

---

**Q7.** A CISO conducts a formal risk assessment and decides which identified risks the organization will accept, transfer, or mitigate. What control category does this represent?

- A) Technical
- B) Operational
- C) Physical
- D) Managerial

---

**Q8.** An IDS flags unusual outbound traffic at 2 AM and generates an alert for the SOC to investigate. What control type is this?

- A) Preventive
- B) Detective
- C) Corrective
- D) Directive

---

**Q9.** A company enforces multifactor authentication for all VPN connections. Which option BEST describes the category and type of this control?

- A) Technical/Preventive
- B) Operational/Directive
- C) Managerial/Detective
- D) Physical/Deterrent

---

**Q10.** *(Day 1 review)* One internal document mandates a minimum 14-character password rotated every 90 days, with no exceptions. A second document recommends — but does not require — the use of a password manager. What is the second document?

- A) Standard
- B) Procedure
- C) Policy
- D) Guideline

---

**Q11.** *(Day 4 review)* An EU-based e-commerce company must allow customers to request deletion of their personal data ("right to be forgotten"). Which framework mandates this?

- A) PCI DSS
- B) GDPR
- C) SOX
- D) FERPA

---

**Q12.** *(Persistent watch item)* A security team deploys a decoy server running intentionally vulnerable services in an isolated network segment, specifically to lure and study attacker behavior. What is this called?

- A) Honeyfile
- B) Honeytoken
- C) Honeypot
- D) Honeynet

---

**Q13.** *(Persistent weak spot)* An attacker calls an employee claiming to be from IT support and uses a fabricated story about an "urgent system upgrade" to convince the employee to reveal their password over the phone. Which term describes the FABRICATED STORY itself, independent of the communication channel used?

- A) Pretexting
- B) Vishing
- C) Smishing
- D) Whaling

---

**Q14.** A database administrator is granted read/write access only to the specific databases required for their job duties — nothing more. This is an example of which security principle?

- A) Need-to-know
- B) Least privilege
- C) Separation of duties
- D) Zero trust

---

**Q15.** A vulnerability scanner flags a server as vulnerable to a specific CVE. Manual verification shows the patch was already applied and the system is not actually vulnerable. What does this scan result represent?

- A) False negative
- B) True positive
- C) True negative
- D) False positive

---

## HOW TO SUBMIT

**Reply with your answers in format:** `1-A, 2-C, 3-B...` (all 15)

I'll grade you, explain every wrong answer with root cause, update your D1 performance estimate, and flag what to drill next.

---
*Day 5 Session | Generated: June 12, 2026*
