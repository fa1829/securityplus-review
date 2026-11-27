# Day 9 of 22 — Digital Forensics
**📅 June 16, 2026 | ⏳ 14 days until exam (June 30)**

---

## BRIEFING: Digital Forensics

Digital forensics is the process of collecting, preserving, analyzing, and presenting digital evidence in a legally defensible manner. CompTIA tests your ability to apply forensic principles in scenario-based questions — the exam loves to trick you on *sequence* and *legal requirements*.

---

### 1. Order of Volatility

Data must be collected in order from **most volatile** (disappears first) to **least volatile** (persists longest). Fail to follow this and you've destroyed evidence.

**Mnemonic: "CPU Runs Caches, Disks Store Files, Networks Archive Everything"**

| Order | Source | Why Volatile? |
|-------|--------|---------------|
| 1st | CPU registers & cache | Lost the instant power cuts |
| 2nd | RAM / memory | Lost on reboot |
| 3rd | Swap / page file | Temp disk memory, overwritten quickly |
| 4th | Running processes | Change constantly |
| 5th | Network connections | Active sessions drop if device reboots |
| 6th | Hard disk / SSD | Persists but can be overwritten |
| 7th | Logs (local) | Can be wiped/rotated |
| 8th | Archived/backup media | Very stable |
| 9th | Remote/cloud logs | Most persistent, third-party controlled |

**⚠️ EXAM TRAP:** "A forensic investigator arrives at a live system. What should they collect FIRST?" → **RAM / memory** (registers/cache are rarely the listed answer; RAM is the practical first step).

---

### 2. Chain of Custody

Ensures evidence integrity from collection through court. Every transfer of evidence must be documented.

**Key elements:**
- **Who** collected it, **when**, **where**, **why**
- Every person who handled it must sign
- Evidence bags, tamper-evident seals, hash verification (MD5/SHA-256 of disk image)
- **Write blockers** — hardware/software that prevents modification during imaging

**Why it matters:** If chain of custody breaks, evidence may be **inadmissible in court**. The exam will ask: "A forensic analyst copies files to a USB without documentation. What is the risk?" → Breaks chain of custody → evidence inadmissible.

---

### 3. Legal Hold

A **legal hold** (also called *litigation hold*) is a directive to **preserve all potentially relevant data** when litigation is anticipated or begins. It **suspends normal retention/deletion policies**.

- Issued by legal counsel
- Applies to email, files, logs, backups — anything relevant
- Violations can result in **spoliation** (evidence destruction) sanctions
- Different from backup — it's specifically about freezing deletion

**⚠️ EXAM TRAP:** "A company's automated retention policy deletes emails after 90 days. An employee sues. What should the company immediately do?" → Issue a **legal hold** — NOT just "make a backup."

---

### 4. Key Forensic Artifacts

These are the digital traces examiners look for:

| Artifact | What it reveals |
|----------|-----------------|
| **Prefetch files** (Windows) | Programs that were executed |
| **Registry hives** | User activity, installed software, USB history |
| **Browser history/cache** | Visited URLs, downloaded files |
| **Event logs** | Login events, service starts, errors (Windows: Security, System, Application) |
| **MFT (Master File Table)** | File creation/modification/deletion metadata |
| **$Recycle.Bin** | Deleted files and timestamps |
| **NTFS journal** | Recent filesystem changes |
| **LNK files** | Recently opened files (shortcut files) |
| **Swap/pagefile.sys** | Fragments of RAM contents |
| **Memory dump (.dmp)** | Full snapshot of RAM — contains passwords, encryption keys, running processes |

---

### 5. Forensic Concepts You Must Know

**Forensic Image vs. Copy:**
- **Forensic image** = bit-for-bit copy of entire disk including slack space, deleted files, unallocated space. Use `dd`, FTK Imager, or EnCase.
- **File copy** = only active files. NOT acceptable for forensics.

**Hash Verification:**
- Before imaging: hash the original. After imaging: hash the copy. They must match.
- Proves **integrity** — the copy is identical to the original.
- Hash mismatch = evidence tampered or corrupted.

**Write Blocker:**
- Physical or software device that **prevents any writes** to the original evidence drive.
- Must be used before connecting evidence to investigation workstation.

**Steganography:**
- Hiding data inside other files (images, audio). Forensic tool: **steganalysis**.

**Carving:**
- Recovering deleted files from unallocated disk space based on file signatures (headers/footers).

**Timeline Analysis:**
- Correlating file timestamps (MAC: Modified, Accessed, Created) to reconstruct events.

---

### 6. Legal and Jurisdictional Considerations

- **Warrant** required in most cases to seize devices
- **Exigent circumstances** — can act without warrant if evidence destruction is imminent
- **Chain of custody** is required for evidence to be admissible
- **eDiscovery** — process of identifying, collecting, and producing electronically stored information (ESI) for legal proceedings
- **RFC 3227** — industry guideline for evidence collection and handling (order of volatility is defined here)

---

### Memory Hooks

- **Chain of Custody = "Who touched it and when"** — document every hand
- **Legal Hold = "Freeze, don't delete"** — overrides retention policies
- **Order of volatility = RAM first, archives last**
- **Write blocker = no writing to original evidence — ever**
- **Forensic image ≠ file copy** — bit-for-bit or it doesn't count

---

### 🎯 EXAM TIPS

1. **"What should be collected FIRST?"** → RAM/memory. CPU registers are technically first but RAM is the practical answer on CompTIA exams.

2. **Legal hold vs. backup:** Legal hold is a *legal directive* to *stop deletion*. A backup is a copy. The exam will try to make you confuse these — legal hold is the correct answer when litigation is mentioned.

3. **Forensic image, not copy:** Any question mentioning preserving deleted files, slack space, or full disk evidence → **forensic image** (bit-for-bit). "Copying files" is wrong and breaks forensic integrity.

---

## PRACTICE TEST — 15 Questions

*Today's focus: Digital Forensics (~9 questions) + D5/D1 weak area review (~6 questions)*

---

**Q1.** A forensic investigator arrives at a compromised workstation that is still powered on. The suspected attacker may have had an active remote session. In what order should the investigator collect evidence?

A) Hard drive image → RAM → Network connections  
B) RAM → Network connections → Hard drive image  
C) Network connections → Hard drive image → RAM  
D) Hard drive image → Network connections → RAM

---

**Q2.** A security analyst creates a forensic copy of a suspect's hard drive using a USB cable connected directly to their investigation laptop. No other tools are used. What critical mistake was made?

A) The analyst should have used FTK Imager instead of a USB cable  
B) The analyst failed to hash the original drive before copying  
C) No write blocker was used, potentially modifying the original evidence  
D) The copy should have been made to a cloud storage location

---

**Q3.** During a legal dispute, a company's HR director asks IT to continue the standard 60-day email deletion policy to save storage costs. The company's legal team has not been consulted. What should IT do?

A) Comply — storage policy takes priority until legal directs otherwise  
B) Suspend deletions and notify legal counsel to issue a legal hold  
C) Create a backup of all emails before continuing deletion  
D) Archive emails to tape and then proceed with deletion

---

**Q4.** A forensic examiner hashes a disk image before and after analysis. The hashes do not match. What does this indicate?

A) The disk image is corrupted and should be reacquired  
B) The original evidence drive was modified during analysis  
C) The hash algorithm is outdated and should be replaced  
D) The evidence has been tampered with or the integrity is compromised

---

**Q5.** An investigator needs to determine what programs were recently executed on a Windows system, even if those programs have since been deleted. Which artifact is MOST useful?

A) Windows Event Log — Application channel  
B) Browser history cache  
C) Prefetch files  
D) MFT ($MFT)

---

**Q6.** A suspect's laptop was seized and transported to the forensics lab. During transport, the evidence bag was left unattended in the investigator's car for two hours. What is the PRIMARY concern?

A) The laptop battery may have died, losing volatile data  
B) The chain of custody has been broken  
C) Physical damage may have occurred to the hard drive  
D) The evidence should have been forensically imaged before transport

---

**Q7.** A forensic analyst needs to recover deleted image files from an unallocated portion of a hard drive. Which technique should be used?

A) Hash verification  
B) Timeline analysis  
C) File carving  
D) Stegananalysis

---

**Q8.** Which of the following BEST describes what a memory dump captures that a hard drive image does not?

A) Deleted files and slack space  
B) Encryption keys, active processes, and plaintext passwords in RAM  
C) Recently modified file timestamps  
D) Network configuration stored in the registry

---

**Q9.** Law enforcement responds to a ransomware incident at a hospital. They want to collect evidence but are concerned the attacker may be remotely wiping data in real time. What legal justification allows them to act WITHOUT a warrant?

A) Legal hold  
B) Exigent circumstances  
C) eDiscovery order  
D) Chain of custody exception

---

**Q10.** An organization's security policy states that employees may not install unauthorized software. After a breach, the forensic team checks Windows prefetch, event logs, and LNK files. What are LNK files PRIMARILY useful for determining?

A) Which user accounts were logged in at the time of the breach  
B) Recently opened files and their paths  
C) Outbound network connections made by the attacker  
D) Software installed without authorization

---

**Q11.** *(D5 — Governance review)* A new security policy mandates that all password complexity rules must meet a minimum of 12 characters with mixed case. An existing legacy system only supports 8-character passwords and cannot be patched. What control type BEST addresses this gap?

A) Deterrent control  
B) Corrective control  
C) Compensating control  
D) Directive control

---

**Q12.** *(D5 — Compliance review)* A US healthcare provider stores patient records on a cloud platform hosted in Germany. Which regulation primarily governs the privacy obligations for EU residents' data on that platform?

A) HIPAA  
B) FERPA  
C) GDPR  
D) PCI DSS

---

**Q13.** *(D1 — Cryptography review)* A web server's certificate has been revoked due to key compromise. A browser checks the certificate's validity status in real time without downloading a full CRL. What mechanism is being used?

A) Certificate Pinning  
B) OCSP  
C) CRL  
D) CA Stapling

---

**Q14.** *(D5 — Risk review)* A company calculates that a server room flood occurs once every 10 years (ARO = 0.1) and the asset value is $500,000 with an exposure factor of 40%. What is the ALE?

A) $200,000  
B) $20,000  
C) $50,000  
D) $2,000

---

**Q15.** *(D1 — Deception tech review)* A file named `employee_salaries_2026.xlsx` is placed on a file server. It contains no real data, but access is monitored. An alert fires when a junior contractor opens it. What type of deception technology is this?

A) Honeypot  
B) Honeynet  
C) Honeyfile  
D) DNS sinkhole

---

## Answer Key (for grading — keep hidden until you reply)

| Q | Answer | Key Concept |
|---|--------|-------------|
| 1 | B | Order of volatility — network connections before disk |
| 2 | C | Write blocker required before any forensic copy |
| 3 | B | Legal hold suspends deletion policies |
| 4 | D | Hash mismatch = integrity compromised |
| 5 | C | Prefetch files = execution history |
| 6 | B | Unattended evidence = chain of custody break |
| 7 | C | File carving = recovering from unallocated space |
| 8 | B | RAM dump captures live process data, keys, passwords |
| 9 | B | Exigent circumstances = warrantless seizure when destruction imminent |
| 10 | B | LNK = recently opened files/paths |
| 11 | C | Compensating control bridges policy gap when fix isn't possible |
| 12 | C | GDPR covers EU residents' data regardless of where company is based |
| 13 | B | OCSP = real-time, CRL = full list download |
| 14 | B | ALE = SLE × ARO = ($500K × 0.40) × 0.1 = $200K × 0.1 = $20,000 |
| 15 | C | Honeyfile = fake file to detect unauthorized access; honeypot = full fake system |

---

*Reply with your answers (e.g. 1-B, 2-C...) and I'll grade you.*
