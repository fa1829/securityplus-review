# Domain 5 — Security Program Management and Oversight (20%)

[← Back to README](../README.md) · ⚠️ = historical weak spot (diagnostic D5 = 25%, my most-improved domain)

Domain 5 is the "business side" of security: governance documents, risk math, vendors, compliance, audits and awareness training. It rewards precise vocabulary, since many answer options are near-synonyms.

---

<a id="obj-5-1"></a>
## 5.1 Summarize elements of effective security governance ⚠️

**Governance** is how leadership sets direction, assigns accountability and checks that security supports business goals.

### The document hierarchy
| Document | Mandatory? | What it answers | Example |
|---|---|---|---|
| **Policy** | Yes | **Why / what** at a high level; management intent | "Customer data shall be protected according to its classification." |
| **Standard** | Yes | **Exactly what**: specific, **measurable** requirements | "Laptops use AES-256 FDE; passwords ≥ 14 characters." |
| **Procedure** | Yes | **How**: step-by-step instructions | "Steps 1–12 to onboard a new user's accounts." |
| **Guideline** | **No** | **Recommendations** and best practice | "Consider using a password manager." |

⚠️ *How to tell them apart:* a number or spec is a **standard**. Numbered steps are a **procedure**. "Should / consider" is a **guideline**. A broad statement of intent is a **policy**.

### Common policies
- **Acceptable use policy (AUP)**: what users may and may not do with company systems.
- **Information security policy**: the umbrella policy for the program.
- **Business continuity** and **disaster recovery** policies.
- **Incident response** policy.
- **SDLC** policy: security built into every phase of development.
- **Change management** policy.

### Common procedures
- **Change management**, **onboarding/offboarding** (grant access on day one; revoke access and recover assets on the last day), **playbooks** (step-by-step responses to specific incident types).

### External considerations
**Regulatory**, **legal**, **industry**, **local/regional**, **national**, **global**. New laws or contracts force updates to policies.

### Monitoring and revision
Review policies **periodically** and **after major changes** (new regulation, breach, reorganization).

### Governance structures
- **Boards** and **committees**: oversight, strategy, risk appetite.
- **Government entities**: regulators.
- **Centralized** (one central team sets policy; consistent) vs **decentralized** (business units set their own; flexible but inconsistent).

### Roles and responsibilities for systems and data
| Role | Responsibility |
|---|---|
| **Owner** | Senior business person **accountable** for the data; sets classification and approves access |
| **Controller** (privacy) | Decides **why and how** personal data is processed |
| **Processor** (privacy) | Processes data **on behalf of** the controller (e.g., a payroll vendor) |
| **Custodian** | IT role that carries out day-to-day protection: backups, encryption, access implementation |
| **Steward** | Ensures data **quality**, metadata and correct use |
| *Data subject* | The person the personal data is about |

---

<a id="obj-5-2"></a>
## 5.2 Explain elements of the risk management process ⚠️

**Risk = likelihood × impact.** The process runs **identify → assess → analyze → record (register) → decide (appetite/tolerance) → treat (strategy) → monitor and report**.

### Risk assessment cadence
**Ad hoc** (triggered by an event, e.g., an acquisition) · **recurring** (scheduled, e.g., annual) · **one-time** (a single project) · **continuous** (ongoing automated monitoring).

### Analysis
- **Qualitative**: relative ratings (high/medium/low), **heat maps**. Fast and subjective.
- **Quantitative**: monetary values. Objective but needs good data.

**The formulas** ⚠️
| Term | Meaning | Formula |
|---|---|---|
| **AV** | Asset value | — |
| **EF** | Exposure factor: % of the asset lost in one event | 0–100% |
| **SLE** | Single loss expectancy: $ lost per event | **SLE = AV × EF** |
| **ARO** | Annualized rate of occurrence: events per year | Once every 5 years = **0.2**; twice a year = **2** |
| **ALE** | Annualized loss expectancy: expected $ lost per year | **ALE = SLE × ARO** |

*Worked example:* AV $100,000, EF 40% → SLE $40,000. ARO 0.2 → **ALE $8,000/year**.
*Rearranged:* SLE = ALE ÷ ARO.
*Control justification:* a control is worth it if (ALE before − ALE after) > its annual cost.
⚠️ An ARO **above 1** makes ALE **bigger** than SLE: **multiply**, never divide.

- **Probability / likelihood**, **impact**, and **exposure factor** together drive prioritization.
- **Inherent risk**: before controls. **Residual risk**: what remains after controls.

### Risk register
A central record of each risk with its description, rating, **risk owner** (the accountable person), treatment, status, **key risk indicators (KRIs)** (metrics warning that risk is rising, e.g., the number of unpatched critical systems) and **risk threshold** (the level that triggers action or escalation).

### Risk appetite and tolerance
- **Risk appetite**: how much risk the organization is **willing to take** to pursue its goals.
  - **Expansionary**: accepts more risk for growth (startups).
  - **Conservative**: accepts little risk (banks, hospitals).
  - **Neutral**: balanced.
- **Risk tolerance**: the acceptable **deviation** around the appetite for a specific objective.

### Risk management strategies
| Strategy | Meaning | Example |
|---|---|---|
| **Transfer** | Shift the financial impact to a third party | Cyber insurance, outsourcing with contract liability |
| **Accept** | Consciously live with it (documented sign-off), when the fix costs more than the loss | Low-impact legacy risk |
| — *Exemption / exception* | Formal, time-bound acceptance of not meeting a requirement | 90-day patch exception |
| **Avoid** | Stop the risky activity entirely | Discontinue a feature or service |
| **Mitigate** | Reduce likelihood or impact with controls | Deploy MFA, patch, segment |

### Risk reporting
Dashboards and reports for leadership and the board: top risks, trends, KRIs.

### Business impact analysis (BIA)
The BIA identifies **critical business functions** and what their disruption would cost. It sets:
- **RTO** (recovery time objective): the **maximum time** to restore the function.
- **RPO** (recovery point objective): the **maximum data loss**, measured in time back to the last good copy. *If backups run every 24 h but the RPO is 4 h, you're non-compliant.*
- **MTTR** (mean time to repair): the average time to fix. **Lower is better**.
- **MTBF** (mean time between failures): the average uptime between failures. **Higher is better**.

---

<a id="obj-5-3"></a>
## 5.3 Explain the processes associated with third-party risk assessment and management ⚠️

Vendors, suppliers and partners extend your attack surface (MSP breaches, SolarWinds). **You can outsource the work, but not the accountability.**

### Vendor assessment
- **Penetration testing** of the vendor (if allowed).
- **Right-to-audit clause**: the contract lets you **inspect** the vendor's controls.
- **Evidence of internal audits** and **independent assessments** (SOC 2 Type II, ISO 27001 certificate).
- **Supply chain analysis**: where components and software come from, and the vendor's own suppliers.

### Vendor selection
- **Due diligence**: research security posture, finances, breach history and references **before** signing.
- **Conflict of interest**: e.g., a procurement manager related to a bidder. These must be disclosed and managed.

### Agreement types ⚠️
| Agreement | Purpose | Binding? |
|---|---|---|
| **SLA** (service-level agreement) | **Measurable performance** targets (uptime 99.9%, response times) **plus penalties / credits** | Yes |
| **MOA** (memorandum of agreement) | Formal statement of each party's responsibilities | More binding than an MOU |
| **MOU** (memorandum of understanding) | Shared **intent** to cooperate | Generally not legally binding |
| **MSA** (master service agreement) | **Umbrella** terms for an ongoing relationship; future work references it | Yes |
| **WO / SOW** (work order / statement of work) | One **specific project's** deliverables, timeline and cost, under the MSA | Yes |
| **NDA** (non-disclosure agreement) | Confidentiality of shared information | Yes |
| **BPA** (business partners agreement) | Partnership terms: profit sharing, responsibilities, decision rights | Yes |

### Ongoing management
- **Vendor monitoring**: continuous review of performance, security posture and news (third-party risk doesn't end at signing).
- **Questionnaires**: standardized security assessments sent to vendors.
- **Rules of engagement (RoE)**: for testing engagements: scope, allowed techniques, hours, contacts, legal authorization.
- Least-privilege, monitored **vendor access** (remote access through PAM or a jump host).

---

<a id="obj-5-4"></a>
## 5.4 Summarize elements of effective security compliance

### Compliance reporting
- **Internal**: to management, the audit committee and the board.
- **External**: to regulators, customers, card brands, partners.

### Consequences of non-compliance
**Fines** · **sanctions** · **reputational damage** · **loss of license** · **contractual impacts** (losing customers or contracts).

### Compliance monitoring
- **Due diligence** (investigating and verifying) vs **due care** (acting responsibly on an ongoing basis).
- **Attestation and acknowledgement**: e.g., employees sign that they read the policies; officers attest to controls.
- **Internal and external** monitoring.
- **Automation**: continuous compliance checks (cloud posture tools, SCAP).

### Privacy
- **Legal implications** at **local/regional**, **national** and **global** levels.
- **Data subject**: the person the data is about. **Controller vs processor** (see 5.1).
- **Ownership** of data.
- **Data inventory and retention**: know what personal data you hold, where and why; keep it only as long as needed.
- **Right to be forgotten**: a GDPR right to have personal data erased.

### Regulations and standards to recognize
| Regulation | Applies to | Key points |
|---|---|---|
| **PCI DSS** | Anyone storing, processing or transmitting **payment card data** | Industry standard enforced by card brands through **contracts** (not a law); 12 requirements; tokenization reduces scope |
| **HIPAA** | US healthcare and their business associates: **PHI** | Privacy and Security Rules; BAAs with vendors |
| **GDPR** | Processing personal data of people **in the EU**, regardless of where the company is | Lawful basis, data subject rights, **72-hour** breach notification to the authority, large fines |
| **SOX** | US **public companies** | Integrity of **financial reporting** and its IT controls |
| **GLBA** | US **financial institutions** | Protect customers' nonpublic financial info |
| **FERPA** | US **education** | Student records |
| **PIPEDA** / **Quebec Law 25** | Canadian private-sector personal information | Law 25 adds stronger consent, privacy-impact assessments and breach reporting in Quebec |

---

<a id="obj-5-5"></a>
## 5.5 Explain types and processes associated with audits and assessments

### Attestation
A formal statement, usually by an independent auditor, about whether controls are designed and working effectively (e.g., a SOC 2 report).

### Internal
- **Compliance** checks against policies and regulations.
- **Audit committee**: board-level oversight of the audit function.
- **Self-assessments**: teams evaluate themselves, often before an external audit.

### External
- **Regulatory** audits and **examinations** (e.g., bank regulators).
- **Assessments** and **independent third-party audits** (a CPA firm issuing SOC 2, an ISO 27001 certification body).

### Penetration testing
| Concept | Meaning |
|---|---|
| **Physical** | Tests facility controls: tailgating, badge cloning, lock picking |
| **Offensive (red team)** | Simulates real attackers |
| **Defensive (blue team)** | Detects and responds |
| **Integrated (purple team)** | Red and blue working together to improve detection |
| **Known environment** (white box) | Full information: diagrams, code, credentials. Thorough and efficient |
| **Partially known** (gray box) | Some information (e.g., IP ranges, a user account) |
| **Unknown environment** (black box) | No information. Most realistic for an outside attacker, but slower |

### Reconnaissance
- **Passive**: gathering information **without touching** target systems (OSINT, DNS records, LinkedIn, job postings, WHOIS).
- **Active**: **interacting** with the target (port scans, vulnerability scans, banner grabbing). Can be detected.
- Other pentest terms: **pivoting / lateral movement** (using one compromised host to reach others), **persistence**, **cleanup**.

---

<a id="obj-5-6"></a>
## 5.6 Given a scenario, implement security awareness practices

### Phishing
- **Campaigns** and **simulations**: send realistic fake phishing emails, measure **click rate and report rate**, and give targeted follow-up training.
- **Recognizing attempts**: urgency, authority, mismatched sender domains, unexpected attachments or payment requests.
- **Responding to reported suspicious messages**: security analyzes the report, removes similar emails, and **thanks the reporter**. Positive reinforcement makes people keep reporting.

### Anomalous behavior recognition
- **Risky**: e.g., disabling security tools, using personal USBs.
- **Unexpected**: e.g., a coworker copying huge amounts of data at night.
- **Unintentional**: e.g., emailing a file to the wrong recipient.

### User guidance and training topics
**Policy/handbooks** · **situational awareness** (tailgating, shoulder surfing) · **insider threat** · **password management** · **removable media and cables** (unknown USBs, malicious charging cables) · **social engineering** · **operational security (OPSEC)** (don't overshare project details or badge photos) · **hybrid/remote work** environments (VPN, secure home Wi-Fi, screen locks, public spaces).

### Reporting and monitoring
- **Initial** (at hire) and **recurring** (periodic) training.
- Track metrics to measure effectiveness and adjust.

### Development and execution
**Develop** the program (content, audience by role, schedule, metrics), then **execute** it (deliver, measure, improve).

### Quick traps
- A number or spec → **standard**. Numbered steps → **procedure**. "Recommended" → **guideline**.
- Insurance → **transfer**. Stop doing it → **avoid**. Sign off and live with it → **accept**.
- "Contract lets us inspect the vendor" → **right-to-audit**.
- "Uptime % plus penalties" → **SLA**. "This project's deliverables" → **SOW**. "Umbrella contract" → **MSA**.
- Tester given diagrams and credentials → **known environment**.
- LinkedIn and DNS research → **passive recon**. Nmap → **active recon**.
- EU customers, wherever the company sits → **GDPR**.
