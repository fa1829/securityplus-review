# Day 19 of 22 — Mixed Review: Architecture (D3) + Security Operations (D4)

**Exam Countdown: 4 DAYS** | June 26, 2026

---

## BRIEFING

Today is pure scenario drilling across your two strongest domains — but "strong" doesn't mean "safe." D3 and D4 questions are where the exam loves to swap similar-sounding technologies and flip the scenario to test edge cases you may have memorized wrong. No new concepts today — just sharper edges on what you already know.

---

## D3 ARCHITECTURE — RAPID REVIEW

### Network Segmentation & DMZ
- **DMZ**: Sits between the internet and internal network. Public-facing servers (web, email, DNS) live here. Firewalls on both sides.
- **Screened subnet**: Another name for a DMZ — common CompTIA phrasing.
- **Air gap**: Physically isolated network with no connection to outside networks. Used for critical OT/ICS systems.
- **VLAN**: Logical segmentation within a network. Does NOT replace firewall controls between segments.

### Zero Trust
- "Never trust, always verify" — trust is never implicit based on location.
- Key components: **identity verification**, **device health checks**, **least privilege access**, **microsegmentation**.
- **SASE (Secure Access Service Edge)**: Combines SD-WAN + cloud-based security (SWG, CASB, ZTNA) into one service. For distributed/remote workforces.
- **SD-WAN**: Software-defined WAN. Manages traffic routing across multiple connections (MPLS, broadband, LTE). Does NOT inherently add security — needs SASE for that.

### Cloud Security
- **Shared Responsibility Model**:
  - IaaS: CSP owns physical + hypervisor; customer owns OS, apps, data.
  - PaaS: CSP owns OS + runtime; customer owns apps + data.
  - SaaS: CSP owns almost everything; customer owns data + access management.
- **CASB**: Sits between users and cloud services. Provides visibility, compliance enforcement, DLP, threat protection.
- **Cloud misconfigurations** = #1 cloud security failure. Examples: public S3 buckets, open security groups, no MFA on root accounts.

### Secure Protocols (Quick Reference)
| Protocol | Port | Use |
|----------|------|-----|
| HTTPS | 443 | Encrypted web |
| SSH | 22 | Encrypted remote shell |
| SFTP | 22 | Encrypted file transfer (runs over SSH) |
| FTPS | 990 | FTP over TLS (different from SFTP) |
| DNSSEC | 53 | DNS with digital signatures |
| LDAPS | 636 | Secure directory lookups |
| S/MIME | — | Email encryption + signing (uses PKI) |
| IPSec | — | Layer 3 VPN; AH for integrity, ESP for encryption |

**Exam trap**: SFTP ≠ FTPS. SFTP runs on port 22 (SSH). FTPS runs on port 990 (TLS over FTP). They are completely different protocols.

---

## D4 SECURITY OPERATIONS — RAPID REVIEW

### Incident Response (NIST SP 800-61)
Phases in order: **Preparation → Detection & Analysis → Containment → Eradication → Recovery → Post-Incident Activity**

- **Containment**: Stop the spread. Isolate affected systems. Do NOT wipe yet.
- **Eradication**: Remove the threat (delete malware, patch vuln, reset credentials).
- **Recovery**: Restore to normal operations. Monitor closely.
- **Lessons Learned**: Done AFTER everything is resolved. Feeds back into Preparation.

**Exam trap**: "Isolation" happens in Containment, NOT Eradication. "Patching" also happens in Eradication, not Recovery.

### Digital Forensics
- **Order of volatility** (most volatile first): CPU registers/cache → RAM → Swap/pagefile → Network connections → Running processes → Disk → Logs → Archived media
- **Chain of custody**: Documents who handled evidence and when. Breaks chain = inadmissible in court.
- **Legal hold**: Preserves data from deletion in anticipation of litigation. Issued BEFORE forensic analysis begins.
- **Write blockers**: Prevent modification of evidence during forensic imaging.

**Exam trap**: You must ALWAYS image a drive before analyzing it. Never analyze the original.

### Detection & Response Tools
- **SIEM**: Aggregates and correlates logs from multiple sources. Generates alerts. Does NOT automatically respond.
- **SOAR**: Adds automation and orchestration on top of SIEM. Can automatically respond (quarantine a host, block an IP).
- **EDR**: Agent on endpoint. Detects, contains, and investigates endpoint threats in real time.
- **NDR**: Network-based detection. Monitors traffic patterns without agents. Good for east-west traffic visibility.
- **XDR**: Extended detection — unifies EDR + NDR + email + cloud into one platform with correlated detections.

**Key distinction**: SIEM = logging/alerting. SOAR = automation/response. EDR = endpoint agent. XDR = unified platform.

### Vulnerability Management
- **CVE**: Unique ID for a known vulnerability.
- **CVSS**: Scoring system (0–10) for severity. Base score, Temporal score, Environmental score.
- **False Positive**: Scanner reports a vulnerability that doesn't actually exist. Wastes remediation effort.
- **False Negative**: Scanner MISSES a real vulnerability. More dangerous — you don't know what you don't know.
- **Patch management cycle**: Scan → Prioritize (by CVSS + asset criticality) → Test patch → Deploy → Verify → Report.

---

## MEMORY HOOKS

- **SASE = "SD-WAN + Security as a Service"** — think "SASE = Safe Access Service Edge"
- **SOAR adds Automation to SIEM** — SIEM sees it, SOAR fixes it
- **XDR = Everything Detection & Response** — EDR for everything
- **Containment → Eradication → Recovery = CER** — "Can't Escape Reality"
- **Order of volatility**: "Can RAM Swap? Nice — Processes Disappear, Logs Archive" (CPU/Cache, RAM, Swap, Network, Processes, Disk, Logs, Archive)
- **False Negative = the dangerous one** — you think you're clean but you're not

---

## EXAM TIPS

1. **"Which tool provides automated response?"** → SOAR, not SIEM. SIEM only alerts. If the question says "automatically" or "orchestrates," it's SOAR.

2. **"A forensic investigator receives a hard drive — first action?"** → Create a forensic image (bit-for-bit copy). NEVER work on the original. Answer: "Make a forensic copy."

3. **Shared responsibility questions always specify the cloud model.** IaaS = you own the OS. SaaS = you own only your data and who has access. When in doubt, SaaS gives customers the least responsibility.

---

## PRACTICE TEST — 15 QUESTIONS

*Weight: ~9 D3/D4 questions + ~6 weak-area review questions*

---

**Q1.** A security analyst is investigating a breach. After isolating the affected system, the team removes the malware and patches the exploited vulnerability. What is the NEXT phase of the incident response process?

- A) Post-incident review
- B) Preparation
- C) Recovery
- D) Detection and Analysis

---

**Q2.** An organization deploys a cloud-based solution that combines SD-WAN with security services including a secure web gateway, CASB, and zero trust network access for remote employees. What technology is this?

- A) VPN concentrator
- B) SASE
- C) SD-WAN with firewall
- D) XDR

---

**Q3.** A forensic analyst receives a hard drive from a compromised workstation. What should the analyst do FIRST before examining the drive?

- A) Run antivirus on the drive
- B) Power on the system and review running processes
- C) Create a forensic image and verify with a hash
- D) Document the chain of custody and submit to legal

---

**Q4.** A company uses a security platform that ingests alerts from its EDR, email security tool, and cloud access broker, then correlates them into a single investigation timeline. What technology best describes this platform?

- A) SIEM
- B) SOAR
- C) XDR
- D) NDR

---

**Q5.** A vulnerability scanner reports a critical finding on a production server. After investigation, the security team determines the server is not actually vulnerable due to a compensating control already in place. This is an example of:

- A) False negative
- B) True positive
- C) False positive
- D) True negative

---

**Q6.** An organization's web servers are accessible from the internet, but internal file servers are not. The web servers sit in a separate network zone with firewall controls on both sides. What is this network zone called?

- A) Extranet
- B) Intranet
- C) Screened subnet
- D) VLAN

---

**Q7.** A user receives an encrypted email that includes a digital signature verifying the sender's identity. What protocol is being used?

- A) PGP only
- B) TLS
- C) S/MIME
- D) DNSSEC

---

**Q8.** Under which cloud service model does the customer retain responsibility for the operating system, middleware, and application runtime?

- A) SaaS
- B) PaaS
- C) IaaS
- D) FaaS

---

**Q9.** A security team wants to automate the response to phishing alerts — automatically pulling the email from all mailboxes and blocking the sender domain without analyst intervention. Which tool enables this?

- A) SIEM
- B) EDR
- C) SOAR
- D) CASB

---

**Q10.** A security analyst needs to monitor east-west traffic between servers in a data center without deploying agents on each server. Which solution is MOST appropriate?

- A) EDR
- B) NDR
- C) SIEM
- D) DLP

---

**Q11.** During a post-incident review, the team realizes that a data breach went undetected for three weeks because a real vulnerability was not flagged by the scanner. This is an example of:

- A) False positive
- B) True negative
- C) False negative
- D) Zero-day

---

**Q12.** A user attempts to connect to an internal resource remotely. The zero trust system verifies the user's identity via MFA, checks that the device meets compliance posture, and grants minimum necessary access. Which zero trust concept does the device check represent?

- A) Least privilege
- B) Microsegmentation
- C) Continuous validation
- D) Device trust / posture assessment

---

**Q13.** A legal team notifies IT that a former employee may be involved in litigation. IT must ensure no relevant data is deleted. What action should IT take immediately?

- A) Begin forensic imaging of the employee's devices
- B) Issue a legal hold
- C) Transfer data to a forensic lab
- D) Enable audit logging on the affected systems

---

**Q14.** An organization moves file sharing to a SaaS platform. A security engineer wants to monitor for sensitive data being shared externally via the platform without installing anything on user endpoints. Which tool should be deployed?

- A) DLP agent
- B) CASB
- C) EDR
- D) NDR

---

**Q15.** A security team discovers that a threat actor moved laterally through the internal network after the initial compromise. Which technology would have been MOST effective at limiting this lateral movement?

- A) SASE
- B) DNSSEC
- C) Microsegmentation
- D) CASB

---

**Reply with your answers (e.g., 1-C, 2-B...) and I'll grade you.**

---

*Day 20 tomorrow: Full Mock Exam — 25 questions across ALL domains, exam-style timing. This is your dress rehearsal.*
