# Security+ SY0-701 Daily Study Tracker
**Exam Date:** June 30, 2026 | **Candidate:** Khandoker Faisal

## Curriculum Map
| Day | Date | Topic | Domain | Status | Score |
|-----|------|-------|--------|--------|-------|
| 1 | Jun 8 | D5 — Governance: Policies, Standards, Guidelines, Procedures | D5 | ✅ Done | 93% (14/15) |
| 2 | Jun 9 | D5 — Risk Management: SLE/ALE/ARO, risk responses | D5 | ✅ Done | 80% (12/15) |
| 3 | Jun 10 | D5 — Third-party Risk: BPA, MOU, SLA, vendor assessments | D5 | ✅ Done | 93% (14/15) |
| 4 | Jun 11 | D5 — Compliance Frameworks: PCI DSS, HIPAA, GDPR, SOX | D5 | — | — |
| 5 | Jun 12 | D1 — Security Controls: 6 types, 4 categories | D1 | — | — |
| 6 | Jun 13 | D1 — Cryptography: symmetric/asymmetric, PKI, OCSP | D1 | — | — |
| 7 | Jun 14 | D1 — Deception Tech, Threat Intel, Social Engineering | D1 | — | — |
| 8 | Jun 15 | D4 — Incident Response: NIST phases, playbooks | D4 | — | — |
| 9 | Jun 16 | D4 — Digital Forensics: volatility, chain of custody | D4 | — | — |
| 10 | Jun 17 | D4 — SIEM, SOAR, EDR, NDR, XDR | D4 | — | — |
| 11 | Jun 18 | D4 — Vulnerability Management: CVE, CVSS, FP/FN | D4 | — | — |
| 12 | Jun 19 | D3 — Cloud Security: shared responsibility, CASB | D3 | — | — |
| 13 | Jun 20 | D3 — Network Architecture: DMZ, Zero Trust, SASE | D3 | — | — |
| 14 | Jun 21 | D3 — Secure Protocols: TLS 1.3, SSH, IPSec, DNSSEC | D3 | — | — |
| 15 | Jun 22 | D2 — Malware: ransomware, RAT, rootkit, APT, fileless | D2 | — | — |
| 16 | Jun 23 | D2 — Social Engineering Advanced: BEC, whaling, pharming | D2 | — | — |
| 17 | Jun 24 | D2 — App Vulnerabilities: OWASP Top 10, SQLi, XSS | D2 | — | — |
| 18 | Jun 25 | Mixed Review — D5 + D1 weak area re-drill | D1+D5 | — | — |
| 19 | Jun 26 | Mixed Review — D3 + D4 scenario-heavy | D3+D4 | — | — |
| 20 | Jun 27 | Full Mock Exam — 25 questions all domains | ALL | — | — |
| 21 | Jun 28 | PBQ Focus + final weak area drill | ALL | — | — |
| 22 | Jun 29 | Exam Eve — formulas, ports, mnemonics, strategy | ALL | — | — |

## Domain Performance Tracker
| Domain | Weight | Diagnostic | Current Best | Target |
|--------|--------|-----------|--------------|--------|
| D1 General Security | 12% | 50% 🔴 | 0% (0/1, Q13 Jun 9) | 80%+ |
| D2 Threats & Vulns | 22% | 86% 🟢 | 0% (0/1, Q14 skipped Jun 9) | 85%+ |
| D3 Architecture | 18% | 83% 🟢 | 100% | 85%+ |
| D4 Operations | 28% | 86% 🟢 | 100% (1/1) | 85%+ |
| D5 Program Mgmt | 20% | 25% 🔴 | 92% (11/12, Jun 9) | 80%+ |

## Known Weak Spots (running list)
- PAM vs NAC ← NEW, bidirectional swap. Wrong both directions Jun 11 (Q3 + Q10, bonus D4 session). PAM = controls privileged admins already inside (vault/rotate/record). NAC = controls whether a device gets ONTO the network (posture check, quarantine VLAN).
- SOW vs SLA vs MSA ← Wrong Jun 10 (Q4). SOW = this project's deliverables/timeline/budget. SLA = recurring performance metrics + penalties. MSA = umbrella contract governing future SOWs. CORRECT Jun 11 (Q11) — improving.
- Honeytoken vs Honeyfile ← Wrong Jun 8 (Q8) AND Jun 9 (Q12 honeypot session); CORRECT Jun 10 (Q12). Credentials/tokens = Honeytoken. Files/docs = Honeyfile. Trending better, keep an eye on it.
- Standard vs Procedure ← NEW PATTERN. Wrong Jun 9 (Q13). Standard = the spec/requirement ("what"). Procedure = step-by-step instructions ("how").
- ARO multiplication direction ← Wrong Jun 9 (Q9). ARO > 1 → ALE > SLE (multiply, don't divide).
- Threat actor types (hacktivist vs nation-state vs script kiddie) ← skipped Jun 9 (Q14), needs review.
- Pretexting vs Vishing (channel vs technique)
- Order of volatility (RAM first, logs last) — got correct Jun 9
- PCI DSS vs GDPR vs HIPAA trigger scenarios — strong, got all correct Jun 8/9

