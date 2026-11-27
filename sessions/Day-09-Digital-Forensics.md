# Day 9 of 22 — Digital Forensics

**📅 Date:** June 16, 2026  
**⏳ Days until exam:** 14 days  
**🎯 Domain:** D4 — Security Operations  
**📊 Your current D4 score:** 86% (strong — keep it sharp)

---

## BRIEFING: Digital Forensics

Digital forensics is the disciplined collection, preservation, and analysis of digital evidence in a way that maintains its legal admissibility. The exam tests whether you know the **right order** to do things and **why** each step matters legally.

---

### 1. Order of Volatility (Most → Least Volatile)

CompTIA expects you to know this cold. Evidence is collected **most volatile first** because it disappears soonest.

| Order | Evidence Type | Why It's Volatile |
|-------|--------------|-------------------|
| 1 | **CPU registers & cache** | Gone when power is cut |
| 2 | **RAM / running processes** | Lost on reboot |
| 3 | **Network connections** (routing tables, ARP cache) | Changes constantly |
| 4 | **Running processes** | Change with system activity |
| 5 | **Temp files / swap/page file** | Overwritten frequently |
| 6 | **Disk (HDD/SSD)** | Persists until overwritten |
| 7 | **Remote logs / cloud** | Usually stable |
| 8 | **Archival media (backups, tapes)** | Very stable |

**Mnemonic: "Can RAM Navigate Past Terribly Dangerous Roads And Traffic?"**  
Cache → RAM → Network → Processes → Temp → Disk → Remote → Archival/Tape

---

### 2. Chain of Custody

A documented, unbroken record proving evidence was **not tampered with** from collection to courtroom.

**What it must include:**
- Who collected it (name, badge/ID)
- When it was collected (date/time)
- Where it was found (exact location)
- How it was handled/stored
- Every person who accessed it since (every transfer = new entry)

**If the chain breaks** → evidence may be **inadmissible** in court. This is the #1 legal risk in forensics.

**Key principle: Preserve, don't modify.** Always work from a **forensic image/copy** — never the original.

---

### 3. Legal Hold (Litigation Hold)

A legal hold is a **directive to preserve** all potentially relevant data when litigation is anticipated or begun.

- Triggered by: lawsuit, regulatory investigation, internal misconduct inquiry
- Suspends normal data retention/deletion policies
- Must cover: emails, files, logs, backups — anything relevant
- Failure to preserve = **spoliation of evidence** → court sanctions, adverse inference

**Legal hold ≠ chain of custody.** Legal hold = "don't delete anything." Chain of custody = "document every hand that touches it."

---

### 4. Forensic Acquisition — Key Terms

| Term | Definition |
|------|-----------|
| **Forensic image** | Bit-for-bit copy of storage media (using tools like `dd`, FTK Imager) |
| **Write blocker** | Hardware/software that prevents any writes to original evidence media |
| **Hash verification** | MD5/SHA-256 hash taken before and after imaging — must match to prove integrity |
| **Steganography** | Hiding data inside other files (images, audio) — forensics must detect it |
| **Data carving** | Recovering deleted files from unallocated disk space |
| **Slack space** | Unused space within a file's allocated cluster — can contain remnant data |

---

### 5. Forensic Artifacts by Source

**Memory (RAM) artifacts:**
- Running processes, open network connections
- Encryption keys in plaintext
- Malware that never touches disk (fileless malware lives here)

**Disk artifacts:**
- Deleted files (recoverable via carving)
- Registry hives (Windows) — user activity, installed software
- Browser history, cookies, cache
- Prefetch files (shows recently executed programs)
- Log files (Event Viewer, /var/log/)

**Network artifacts:**
- Packet captures (PCAP files)
- NetFlow / firewall logs
- DNS query logs

**Cloud/remote artifacts:**
- Access logs, API calls
- Virtual machine snapshots

---

### 6. Key Forensics Concepts for the Exam

**Right to audit clause** — contract provision allowing an organization to audit a third party's security controls. Common in vendor agreements.

**eDiscovery** — legal process of identifying and producing electronically stored information (ESI) for litigation. Overlaps with forensics but is legally driven.

**Preservation vs. Collection vs. Analysis vs. Reporting** — the four phases of forensic investigation. The exam may test order.

**Timeline analysis** — correlating timestamps across multiple sources (logs, filesystem metadata) to reconstruct what happened.

**Anti-forensics** — techniques attackers use to hamper investigation: timestamp manipulation, file wiping, encryption, steganography.

---

### 7. Common Exam Traps

**🚨 EXAM TIP 1 — Volatility order is always the same:**  
When asked what to collect FIRST during an incident, it's always RAM/memory — not disk, not logs. Disk and logs come later. Many students pick disk first because it feels more "complete."

**🚨 EXAM TIP 2 — Chain of custody is about documentation, not technical integrity:**  
Hash verification proves the data wasn't altered (technical integrity). Chain of custody proves who handled it and when (legal integrity). The exam distinguishes these. A question might describe a hash mismatch and ask what was violated — answer is integrity/hash, not chain of custody.

**🚨 EXAM TIP 3 — Legal hold is triggered by *anticipation* of litigation, not just after it starts:**  
"Litigation is anticipated" is enough to trigger preservation duties. You don't need a filed lawsuit.

---

## PRACTICE TEST — 15 Questions

*Today's focus: Digital Forensics (~9 Qs) + Weak area review: D5 Governance/Compliance (~3 Qs) + D1 Controls/Crypto (~3 Qs)*

---

**Q1.** A forensic investigator arrives at a compromised workstation that is still powered on. The attacker is suspected of using fileless malware. What should the investigator do FIRST?

A) Power down the machine to prevent further damage  
B) Take a forensic image of the hard drive  
C) Capture the contents of RAM before powering off  
D) Review the Windows Event Logs on disk  

---

**Q2.** During a forensic investigation, an analyst creates an MD5 hash of the original drive, then hashes the forensic image copy. The hashes match. What has been demonstrated?

A) Chain of custody has been maintained  
B) The image is an exact, unaltered copy of the original  
C) Legal hold procedures were followed  
D) The evidence is admissible in court  

---

**Q3.** A company receives notice that it may be named in a lawsuit next month. Before any legal action is filed, the CISO instructs IT to stop all scheduled log deletions. This is an example of:

A) Chain of custody initiation  
B) Data classification  
C) Legal hold  
D) eDiscovery production  

---

**Q4.** An investigator is collecting evidence from a compromised server. In what order should the following be collected?

1. Hard drive image  
2. ARP cache  
3. Running process list  
4. Archival tape backup  

A) 1, 2, 3, 4  
B) 2, 3, 1, 4  
C) 3, 2, 1, 4  
D) 4, 3, 2, 1  

---

**Q5.** A forensic examiner plugs a suspect USB drive directly into their workstation to begin analysis. What critical error has been made?

A) Evidence should only be analyzed in a virtual machine  
B) No write blocker was used, risking modification of the original evidence  
C) The USB should have been hashed before transport  
D) eDiscovery must be initiated before examination  

---

**Q6.** An attacker deleted files from a victim's hard drive before fleeing. A forensic investigator is attempting to recover those files from unallocated disk space. This technique is called:

A) Slack space analysis  
B) Steganography detection  
C) Data carving  
D) Timeline correlation  

---

**Q7.** During a forensic investigation, a chain of custody form is found to be missing one transfer entry from when the hard drive was handed from the first responder to the forensic lab. What is the most likely consequence?

A) The hash values will be invalidated  
B) The evidence may be ruled inadmissible in court  
C) Legal hold must be reinitiated  
D) The data must be re-imaged from the original source  

---

**Q8.** A security analyst suspects an attacker hid exfiltrated data inside image files before uploading them to a cloud storage service. What forensic technique would detect this?

A) Data carving  
B) Steganography analysis  
C) Timeline analysis  
D) Slack space examination  

---

**Q9.** A forensic investigation must establish when a file was created, last accessed, and last modified on a Windows system. Which artifact provides this information?

A) Prefetch files  
B) File system metadata (MAC times)  
C) Registry hives  
D) Browser cache  

---

**Q10.** Which of the following best describes the purpose of a **right to audit clause** in a vendor contract?

A) Grants the vendor the right to inspect the customer's network for vulnerabilities  
B) Allows the contracting organization to assess the vendor's security controls  
C) Requires both parties to retain logs for a minimum of 7 years  
D) Establishes the acceptable use policy for shared systems  

---

**Q11.** An organization processes payment card data and must comply with security standards, while another team handles EU customer data and must comply with data protection regulations. Which pair of frameworks applies, respectively?

A) HIPAA and FERPA  
B) SOX and CMMC  
C) PCI DSS and GDPR  
D) GDPR and PCI DSS  

---

**Q12.** A security policy states that employees must use 12-character passwords with complexity requirements. This document is BEST classified as a:

A) Guideline  
B) Procedure  
C) Standard  
D) Framework  

---

**Q13.** An IDS generates an alert for malicious traffic, but investigation reveals the traffic was legitimate. Which term describes this event?

A) True positive  
B) False negative  
C) True negative  
D) False positive  

---

**Q14.** An organization cannot immediately patch a critical vulnerability in an ICS system because patching would require a 48-hour production shutdown. They deploy an IDS to monitor for exploitation attempts. This is an example of a:

A) Corrective control  
B) Compensating control  
C) Deterrent control  
D) Directive control  

---

**Q15.** A certificate authority (CA) publishes a list of certificates that have been revoked before their expiration date. What is this list called?

A) OCSP  
B) CRL  
C) PKI revocation feed  
D) Certificate pinning registry  

---

## Answer Key (for grading — keep hidden until submission)

> Reply with your answers in format: **1-A, 2-B, 3-C...** and I'll grade you with full explanations.

---

*Day 9 complete. 14 days to exam day. Tomorrow: SIEM, SOAR, EDR, NDR, XDR — detection and response tools.*
