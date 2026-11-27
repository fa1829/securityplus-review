# Domain 5 — Security Program Management and Oversight (20%)

> ⚠️ = historical weak spot (diagnostic D5 = 25% → most improved domain).

---

## 5.1 Elements of effective security governance ⚠️

**The document hierarchy**
| Doc | Mandatory? | Answers | Example |
|---|---|---|---|
| **Policy** | Yes | *Why/what* at high level | "All data shall be protected" |
| **Standard** | Yes | *What exactly* — measurable spec | "AES-256; passwords ≥ 14 chars" |
| **Procedure** | Yes | *How* — step by step | "Steps to onboard a user" |
| **Guideline** | **No** — advisory | Recommendations | "Consider a password manager" |

- **Policies**: AUP, information security, business continuity, disaster recovery, incident response, SDLC, change management.
- **Procedures**: change management, onboarding/offboarding, **playbooks**.
- **External considerations**: regulatory, legal, industry, local/regional, national, global.
- **Monitoring and revision**.
- **Governance structures**: boards, committees, government entities, centralized vs decentralized.
- **Roles for systems and data**
| Role | Responsibility |
|---|---|
| **Owner** | Accountable; sets classification (senior exec) |
| **Controller** | Decides *why/how* personal data is processed (GDPR) |
| **Processor** | Processes data *on behalf of* controller |
| **Custodian / steward** | Day-to-day handling, backups, implements controls (IT) / data quality |

---

## 5.2 Risk management process ⚠️

- **Identification → Assessment → Analysis → Register → Tolerance/Appetite → Strategy → Reporting**.
- Assessment cadence: ad hoc, recurring, one-time, continuous.
- **Qualitative** (high/med/low, heat map) vs **Quantitative** ($):
  - **SLE = AV × EF**
  - **ALE = SLE × ARO** ⚠️ *(ARO = 2 means twice a year → multiply, ALE gets bigger)*
  - ARO once every 5 years = 0.2.
- **Probability / likelihood**, **impact**, **exposure factor**.
- **Risk register**: risk owners, key risk indicators (**KRIs**), risk threshold.
- **Risk appetite**: expansionary / conservative / neutral. **Risk tolerance** = acceptable deviation.
- **Risk responses**
| Strategy | Example |
|---|---|
| **Transfer** | Cyber insurance, outsourcing |
| **Accept** | Cost of fix > loss; documented sign-off. **Exemption / exception** |
| **Avoid** | Stop the risky activity entirely |
| **Mitigate** | Add controls to reduce |
- **Business impact analysis (BIA)**:
  - **RTO** = max time to restore. **RPO** = max data loss (time since last good backup).
  - **MTTR** = mean time to repair (lower = better). **MTBF** = mean time between failures (higher = better).

---

## 5.3 Third-party risk assessment and management ⚠️

- **Vendor assessment**: penetration testing, **right-to-audit clause**, evidence of internal audits, independent assessments, **supply chain analysis**.
- **Vendor selection**: due diligence, conflict of interest.
- **Agreement types**

| Agreement | Purpose |
|---|---|
| **SLA** | Measurable performance (uptime 99.9%) + penalties |
| **MOA** | Formal agreement of responsibilities (more binding than MOU) |
| **MOU** | Intent to cooperate; generally non-binding |
| **MSA** | Umbrella terms governing future work/SOWs |
| **WO / SOW** | Specific project deliverables, timeline, cost |
| **NDA** | Confidentiality |
| **BPA** | Business partnership: profits, responsibilities between partners |

- **Vendor monitoring**, **questionnaires**, **rules of engagement** (pentest scope/limits).

---

## 5.4 Elements of effective security compliance

- **Compliance reporting**: internal, external.
- **Consequences of non-compliance**: fines, sanctions, reputational damage, loss of license, contractual impacts.
- **Compliance monitoring**: due diligence/care, attestation & acknowledgement, internal/external, automation.
- **Privacy**: legal implications (local/regional, national, global), **data subject**, controller vs processor, ownership, **data inventory and retention**, **right to be forgotten** (GDPR).

| Regulation | Triggers on |
|---|---|
| **PCI DSS** | Payment card data (contractual, not law) |
| **HIPAA** | US health info (PHI) |
| **GDPR** | Personal data of people in the EU — 72-hr breach notification to authority |
| **SOX** | US public company financial reporting |
| **GLBA** | US financial institutions' customer data |
| **FERPA** | US student records |
| **PIPEDA / Quebec Law 25** | Canadian personal info (context for me in Montreal) |

---

## 5.5 Audits and assessments

- **Attestation**; **internal** (compliance, audit committee, self-assessment); **external** (regulatory, examinations, assessment, independent third-party audit).
- **Penetration testing**
| Term | Meaning |
|---|---|
| Physical | Break into building |
| Offensive / defensive / integrated | Red / blue / purple team |
| **Known environment** | White box — full info |
| **Partially known** | Gray box |
| **Unknown environment** | Black box — no info |
| Reconnaissance | **Passive** (OSINT, no contact) vs **active** (scanning, touches target) |

---

## 5.6 Security awareness practices (scenario)

- **Phishing campaigns**: recognizing attempts, responding to reported suspicious messages, **simulations**.
- **Anomalous behavior recognition**: risky, unexpected, unintentional.
- **User guidance/training**: policy/handbooks, situational awareness, insider threat, password mgmt, removable media/cables, social engineering, operational security, **hybrid/remote work**.
- **Reporting and monitoring**: initial vs recurring; **development** and **execution** of the program.

### Quick traps
- "Must be followed, specific number" → **standard**. "Steps" → **procedure**. "Recommended" → **guideline**.
- "Buy insurance" → **transfer**. "Stop offering the service" → **avoid**.
- "Contract lets us inspect the vendor" → **right-to-audit clause**.
- "Tester given network diagrams and credentials" → **known environment**.
