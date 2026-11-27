# Day 8 of 22 — Incident Response: NIST Phases, Playbooks, Tabletop Exercises
**📅 June 15, 2026 | ⏳ 15 days until exam (June 30)**

Domain: **D4 Security Operations (28% of exam — your strongest domain, 86% diagnostic)**

---

## BRIEFING

### The Incident Response Lifecycle (7 phases)

CompTIA's IR process (objective 4.8) extends NIST's 4-phase model into 7 steps. Scenarios almost always describe an action and ask "what phase is this?"

| Phase | What Happens | Examples |
|---|---|---|
| **1. Preparation** | BEFORE any incident — plan, train, tools, playbooks, comms plan ready | IR plan written, staff trained, contact list current |
| **2. Detection** | Noticing something happened | SIEM alert fires, IDS triggers, user reports phishing |
| **3. Analysis** | Figuring out scope, root cause, severity | Reviewing logs to determine which accounts/hosts are affected |
| **4. Containment** | STOP THE SPREAD — isolate, don't fix yet | Disabling a switch port, segmenting a VLAN, disabling an account |
| **5. Eradication** | REMOVE the root cause | Deleting malware, closing the exploited vulnerability/patch |
| **6. Recovery** | Return to normal operations safely | Restoring from clean backups, redeploying systems, monitoring for recurrence |
| **7. Lessons Learned** | Retrospective — improve for next time | After-action report (AAR), updating the IR plan/playbooks |

**Memory hook:** *"Please Don't Allow Crooks Easy Re-entry, Learn"* → **P-D-A-C-E-R-L**

---

### Containment vs. Eradication (THE #1 trap in this topic)

- **Containment** = stop the bleeding. Isolate the wound. The malware/attacker may still be present, but it can't spread further.
- **Eradication** = remove the infection itself. Delete the malware, close the vulnerability, remove the attacker's foothold.

**Memory hook:** Containment = put it in a box. Eradication = throw the box away.

---

### Playbooks vs. Tabletop Exercises vs. Simulations

| Term | What It Is |
|---|---|
| **Playbook** | A predefined, step-by-step procedure for handling a SPECIFIC incident type (ransomware playbook, phishing playbook). Ensures consistency and speed — no improvising under pressure. |
| **Tabletop exercise** | Discussion-based walkthrough. Team sits in a room and TALKS through "what would we do if X happened" using the playbook — no live systems touched. Lowest-impact, cheapest way to find gaps. |
| **Simulation** | Hands-on, functional exercise — team actually performs response actions against test/live systems. Higher fidelity, higher cost/risk. |

**Memory hook:** Tabletop = talk it out. Simulation = act it out.

---

### Lessons Learned / After-Action Report (AAR)

The final phase loops back into Preparation. The team documents:
- What happened, timeline, root cause
- What worked / what didn't
- Updates to IR plan, playbooks, training, and technical controls

This is how an organization's detective/preventive controls actually improve over time — exam questions framing "we updated our policy/playbook after an incident" = **Lessons Learned**, even if the update itself looks like a Preparation activity.

---

## EXAM TIPS

1. **"Isolate/segment/disable [the affected thing]" = Containment.** "Remove/delete/patch [the root cause]" = Eradication. The exam loves describing both actions in the same paragraph and asking which phase the FIRST or SECOND action belongs to — read carefully which action the question is pointing at.

2. **If live/production systems are touched during an exercise → it's NOT a tabletop.** "The team discussed their response in a meeting" is the giveaway phrase for tabletop, every time.

3. **A SIEM/IDS *alert* = Detection. Figuring out *what it means* = Analysis.** If a question describes both an alert firing AND someone investigating it, the alert itself is Detection — the investigation is Analysis.

---

## PRACTICE TEST — 15 Questions

*Answer format: reply with "1-A, 2-B..." etc.*

---

**Q1.** During a ransomware outbreak, the security team immediately disables the switch port for the infected workstation to prevent the malware from spreading to other devices on the network. The malware is still present on the device. Which IR phase does this represent?

- A) Eradication
- B) Recovery
- C) Containment
- D) Detection

---

**Q2.** After isolating an infected server, the IR team identifies the malware variant, removes it from the system, and patches the vulnerability that allowed the initial compromise. Which IR phase is this?

- A) Containment
- B) Eradication
- C) Analysis
- D) Recovery

---

**Q3.** Following a confirmed breach, the IR team restores affected servers from known-clean backups, redeploys them into production, and closely monitors them for any signs of reinfection over the following weeks. Which IR phase is this?

- A) Eradication
- B) Containment
- C) Recovery
- D) Preparation

---

**Q4.** Two weeks after a security incident, the IR team holds a formal review meeting, documents what went wrong, identifies gaps in their response, and updates the organization's incident response plan and playbooks accordingly. Which IR phase is this?

- A) Recovery
- B) Analysis
- C) Lessons Learned
- D) Containment

---

**Q5.** A security team gathers in a conference room to verbally walk through how they would respond to a hypothetical ransomware attack, referencing their existing playbook, without touching any live or test systems. What type of exercise is this?

- A) Simulation
- B) Walkthrough audit
- C) Penetration test
- D) Tabletop exercise

---

**Q6.** An organization maintains a document that outlines the exact step-by-step actions the SOC must take whenever a phishing email is reported — including how to quarantine the message, identify other recipients, and notify affected users. What is this document called?

- A) Policy
- B) Playbook
- C) Standard
- D) Tabletop guide

---

**Q7.** Before any incident occurs, an organization writes its incident response plan, trains staff on their roles, ensures contact lists and tools are current, and pre-builds playbooks for common incident types. Which IR phase does this activity belong to?

- A) Detection
- B) Preparation
- C) Analysis
- D) Lessons Learned

---

**Q8.** A SIEM generates an automated alert at 2 AM for an unusual spike in outbound traffic from a database server. An analyst is paged and begins reviewing logs the next morning to determine the scope of the issue. What IR phase does the SIEM ALERT itself represent?

- A) Analysis
- B) Detection
- C) Containment
- D) Preparation

---

**Q9.** Unlike a tabletop exercise, a simulation exercise involves which of the following?

- A) A purely discussion-based walkthrough of the IR plan
- B) Reviewing the previous year's incident reports
- C) Hands-on execution of response actions against live or test systems
- D) Updating the organization's security policy documents

---

**Q10.** *(Day 1 review — Standards vs. Guidelines)* A company document specifies that all corporate laptops MUST use AES-256 full-disk encryption, with no exceptions, as a mandatory technical requirement supporting the broader encryption policy. What type of document is this?

- A) Guideline
- B) Procedure
- C) Standard
- D) Policy

---

**Q11.** *(Day 4 review — PCI DSS vs. GDPR)* An online retailer that accepts Visa and Mastercard payments must implement network segmentation, encrypt stored cardholder data, and restrict access to systems that process payment card information. Which framework mandates these requirements?

- A) GDPR
- B) HIPAA
- C) PCI DSS
- D) SOX

---

**Q12.** *(Persistent weak spot — Honeyfile)* A security team places a file named "Executive_Salaries_2026.xlsx" on a file server. The file contains no real data — it exists solely so that an alert fires if anyone ever opens or copies it. What is this called?

- A) Honeypot
- B) Honeynet
- C) Honeytoken
- D) Honeyfile

---

**Q13.** *(Persistent weak spot — Pretexting vs. Vishing)* An attacker calls a company help desk claiming to be a traveling executive locked out before an urgent client meeting, using researched details about the executive's name, travel schedule, and reporting chain to make the story believable. Which term describes the FABRICATED SCENARIO/IDENTITY itself, independent of the phone channel used?

- A) Vishing
- B) Smishing
- C) Pretexting
- D) Whaling

---

**Q14.** *(Persistent weak spot — Least Privilege vs. Need-to-Know)* A financial analyst's role would technically permit read access across the entire finance system. However, the analyst is restricted to viewing only their own department's budget reports, because they have no business reason to view other departments' data. Which principle is being applied?

- A) Least privilege
- B) Separation of duties
- C) Need-to-know
- D) Zero trust

---

**Q15.** *(Persistent weak spot — False Positive vs. False Negative)* A vulnerability scanner does NOT flag a server as vulnerable to a known critical CVE. During a penetration test, testers successfully exploit that exact CVE on the same server. What does this scan result represent?

- A) False positive
- B) True positive
- C) False negative
- D) True negative

---

## HOW TO SUBMIT

**Reply with your answers in format:** `1-A, 2-C, 3-B...` (all 15)

I'll grade you, explain every wrong answer with root cause, update your D4 performance estimate, and flag what to drill next.

---
*Day 8 Session | Generated: June 15, 2026*
