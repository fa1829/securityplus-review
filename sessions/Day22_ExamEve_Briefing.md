# Day 22 of 22 — Exam Eve: Formulas, Ports, Mnemonics & Exam Day Strategy

**⏰ Exam is TOMORROW — June 30, 2026**

You've put in 22 days of focused work. Today is about locking in the fast-recall facts that cost points when you blank under pressure. No new concepts — only consolidation.

---

## PART 1: RISK FORMULAS (Must-Know)

| Formula | Meaning |
|---------|---------|
| **SLE = AV × EF** | Single Loss Expectancy = Asset Value × Exposure Factor |
| **ALE = SLE × ARO** | Annual Loss Expectancy = SLE × Annual Rate of Occurrence |
| **ARO** | How many times per year a threat occurs (e.g., 0.5 = once every 2 years) |

**Example:** Server worth $100,000. Fire destroys 40% of it. Fire happens once every 5 years.
- SLE = $100,000 × 0.40 = **$40,000**
- ARO = 1/5 = **0.2**
- ALE = $40,000 × 0.2 = **$8,000/year**

**Exam trap:** They give you ALE and ARO, ask for SLE. Rearrange: SLE = ALE ÷ ARO.

---

## PART 2: CRITICAL PORT NUMBERS

### Must-Know Ports (exam hits these constantly)

| Port | Protocol | Remember |
|------|----------|---------|
| 20/21 | FTP (data/control) | 21 = control, 20 = data transfer |
| 22 | SSH, SFTP, SCP | "22 = Secure Shell" |
| 23 | Telnet | Insecure — never use |
| 25 | SMTP | Email sending |
| 53 | DNS | Domain lookups |
| 67/68 | DHCP | Server=67, Client=68 |
| 80 | HTTP | Plain web |
| 110 | POP3 | Old email retrieval |
| 143 | IMAP | Email retrieval (keeps on server) |
| 161/162 | SNMP | 161=query, 162=trap |
| 389 | LDAP | Directory services (unencrypted) |
| 443 | HTTPS | Secure web |
| 445 | SMB | Windows file sharing |
| 465/587 | SMTP (TLS) | Secure email sending |
| 514 | Syslog | Log forwarding |
| 636 | LDAPS | LDAP over SSL |
| 993 | IMAPS | Secure IMAP |
| 995 | POP3S | Secure POP3 |
| 1433 | MSSQL | Microsoft SQL Server |
| 1521 | Oracle DB | Oracle database |
| 3306 | MySQL | MySQL database |
| 3389 | RDP | Remote Desktop Protocol |
| 5060/5061 | SIP | VoIP (5061=TLS) |
| 8080 | HTTP alt | Web proxy / alternate HTTP |

**Mnemonic — The Big 6 you MUST have cold:**
> **"SHARD"** — SSH(22), HTTP(80), HTTPS(443), RDP(3389), DNS(53)
> Plus: FTP(21), SMTP(25), LDAP(389)

---

## PART 3: COMPLIANCE FRAMEWORKS CHEAT SHEET

| Framework | Who it protects | Key requirement |
|-----------|----------------|-----------------|
| **PCI DSS** | Credit card holders | 12 requirements; any org processing cards |
| **HIPAA** | Patient health info (PHI) | US healthcare; BAA required for vendors |
| **GDPR** | EU citizen data | 72-hr breach notification; right to erasure |
| **SOX** | Investors/shareholders | Financial records integrity; US public companies |
| **FERPA** | Student education records | US educational institutions |
| **CMMC** | Defense contractor data (CUI) | DoD supply chain; tiered levels 1–3 |
| **GLBA** | Bank customer financial data | US financial institutions |

**GDPR vs HIPAA trap:** GDPR = 72-hour breach notification. HIPAA = 60 days. They love to swap these.

---

## PART 4: AUTHENTICATION FACTORS

| Factor | Type | Example |
|--------|------|---------|
| Something you **know** | Knowledge | Password, PIN, security question |
| Something you **have** | Possession | Smart card, token, phone |
| Something you **are** | Inherence | Fingerprint, retina, voice |
| Somewhere you **are** | Location | GPS geofencing |
| Something you **do** | Behavior | Typing rhythm, gait |

**MFA** = 2+ DIFFERENT factor types. Two passwords = NOT MFA (both are "know").

---

## PART 5: ENCRYPTION ALGORITHMS

### Symmetric (same key, fast, bulk data)
| Algorithm | Key Size | Notes |
|-----------|----------|-------|
| AES | 128/192/256-bit | Gold standard; use AES-256 |
| 3DES | 168-bit effective | Legacy; being phased out |
| Blowfish/Twofish | 64–448-bit | Older; rarely tested |
| RC4 | Variable | Broken; WEP used it |

### Asymmetric (key pair, slow, key exchange/signatures)
| Algorithm | Use | Notes |
|-----------|-----|-------|
| RSA | Encryption + signatures | 2048-bit minimum |
| ECC | Mobile/IoT encryption | Smaller keys, same strength |
| Diffie-Hellman | Key exchange ONLY | Can't encrypt data |
| DSA | Digital signatures ONLY | No encryption |

### Hashing (one-way, integrity)
| Algorithm | Output | Status |
|-----------|--------|--------|
| MD5 | 128-bit | Broken — collision attacks |
| SHA-1 | 160-bit | Deprecated |
| SHA-256 | 256-bit | Current standard |
| SHA-3 | Variable | Newest, different design |
| bcrypt | Variable | Password storage; salted |

**Exam trap:** "Which provides confidentiality AND integrity?" → Encryption provides confidentiality. Hashing provides integrity. Digital signatures provide both integrity AND non-repudiation.

---

## PART 6: SECURITY CONTROLS QUICK MAP

### Categories (think: WHERE it operates)
- **Technical** — Firewalls, encryption, ACLs, MFA
- **Managerial/Administrative** — Policies, risk assessments, security awareness training
- **Operational** — Guards, background checks, procedures
- **Physical** — Locks, cameras, fences, bollards

### Types (think: WHAT it does)
- **Preventive** — Stops the attack (firewall, fence, policy)
- **Detective** — Finds the attack (IDS, SIEM, audit log)
- **Corrective** — Fixes after attack (patch, restore from backup)
- **Deterrent** — Discourages attack (warning signs, cameras visible)
- **Compensating** — Temporary substitute for a primary control
- **Directive** — Tells people what to do (policy, procedure, training)

**Mnemonic — Types:** **"Pre-Det-Cor-Det-Com-Dir"** → **"Prevent Detecting Correctly Deters Common Directions"**

---

## PART 7: CONFUSING PAIRS — FINAL DRILL

### Standards vs Guidelines
- **Standard** = MANDATORY, specific, measurable (e.g., "all passwords must be 12+ chars")
- **Guideline** = RECOMMENDED, flexible, advisory
- **Policy** = High-level mandatory statement ("we will protect data")
- **Procedure** = Step-by-step HOW-TO

### Honeyfile vs Honeypot
- **Honeypot** = Fake SYSTEM that lures attackers
- **Honeyfile** = Fake FILE placed to detect unauthorized access (e.g., "passwords.txt" with alerts)
- **Honeynet** = Network of honeypots

### Pretexting vs Vishing
- **Pretexting** = Creating a FAKE SCENARIO/identity to extract info ("I'm from IT, I need your password")
- **Vishing** = Social engineering via VOICE/PHONE (could use pretexting as the method)
- Key: Pretexting is the TECHNIQUE; vishing is the CHANNEL

### Least Privilege vs Need-to-Know
- **Least Privilege** = Users get MINIMUM permissions needed for their job (access control principle)
- **Need-to-Know** = Access only to info REQUIRED for a specific task (especially classified/compartmented info)
- Both limit access — but need-to-know is more about information compartmentalization

### False Positive vs False Negative
- **False Positive** = Alert fires but NO real threat (IDS alerts on legit traffic → annoying, wastes time)
- **False Negative** = Real threat but NO alert (IDS misses actual attack → DANGEROUS)
- **Remember:** FP = Crying wolf. FN = Missing the wolf.

### PCI DSS vs GDPR
- **PCI DSS** = Credit cards, payment processors, global, 12 requirements, set by card brands
- **GDPR** = EU personal data, ANY org with EU customers, 72-hr notification, fines up to 4% global revenue

---

## PART 8: INCIDENT RESPONSE PHASES (NIST)

1. **Preparation** — Policies, tools, training before incident
2. **Detection & Analysis** — Identify and confirm incident
3. **Containment** — Stop the spread (short-term + long-term)
4. **Eradication** — Remove threat (malware, attacker access)
5. **Recovery** — Restore systems, monitor
6. **Post-Incident Activity** — Lessons learned, report

**Mnemonic:** **"Please Do Call Every Response Person"**

---

## PART 9: ORDER OF VOLATILITY (Forensics)

Most volatile → Least volatile:
1. CPU registers & cache
2. RAM / memory
3. Swap/page file
4. Network connections/state
5. Running processes
6. Disk storage
7. Logs (remote/archived)
8. Archived media / backups

**Rule:** Always capture most volatile first. RAM before disk. Disk before logs.

---

## PART 10: EXAM DAY STRATEGY

### Before the Test
- Arrive 15 min early with TWO forms of ID
- You'll get a brain dump sheet — immediately write: SLE/ALE formulas, ports, NIST phases
- 90 minutes, up to 90 questions, passing = 750/900

### During the Test
- **PBQs (Performance-Based Questions)** appear first — don't panic, skip and come back
- **Flag difficult questions** and come back; don't spend 10 min on one question
- **Eliminate obviously wrong answers first** — CompTIA often has 2 clearly wrong distractors
- **Read the LAST sentence of each scenario** — that's where the real question is
- If choosing between 2 similar answers, ask: "What does CompTIA want me to say here?" → prefer the more conservative, policy-driven answer

### CompTIA Answer Patterns
- "Which is the BEST..." → Often the most comprehensive, not just correct
- When in doubt between technical and policy answer → **policy often wins**
- Questions about authentication weaknesses → **MFA is almost always the answer**
- Questions about MOST secure protocol → **TLS 1.3 > TLS 1.2 > SSL** (SSL is never correct)
- "Should be done FIRST" in IR → **Containment comes before Eradication**

### Your Domain Targets Tomorrow
| Domain | Your Strength | Focus Level |
|--------|--------------|-------------|
| D1 General Security Concepts | ~65% | ⚠️ HIGH — review controls + crypto |
| D2 Threats & Vulnerabilities | ~86% | ✅ LOW — trust your prep |
| D3 Architecture | ~83% | ✅ LOW — trust your prep |
| D4 Security Operations | ~86% | ✅ LOW — trust your prep |
| D5 Program Management | ~50% | ⚠️ HIGH — review risk formulas + compliance |

---

## PRACTICE TEST — DAY 22 (15 Questions)

**Focus: Mixed review — high-yield exam traps across all domains**

---

**Q1.** An organization wants to ensure that employees receive only the access required to complete their assigned job functions and nothing more. Which principle is being applied?

A) Separation of duties  
B) Need-to-know  
C) Least privilege  
D) Job rotation  

---

**Q2.** A server is valued at $500,000. A ransomware attack is estimated to destroy 30% of its data. Ransomware hits this server on average twice per year. What is the ALE?

A) $150,000  
B) $300,000  
C) $75,000  
D) $500,000  

---

**Q3.** A security analyst receives 200 alerts per day from the IDS. After investigation, 190 are found to be legitimate traffic incorrectly flagged. What issue does this represent?

A) High false negative rate  
B) High false positive rate  
C) High true positive rate  
D) Low detection rate  

---

**Q4.** A company processes Visa and Mastercard payments online. Which compliance framework MUST they adhere to?

A) HIPAA  
B) GDPR  
C) PCI DSS  
D) SOX  

---

**Q5.** An attacker calls the help desk claiming to be the CEO traveling abroad who forgot their password and needs immediate access. Which social engineering technique is this?

A) Vishing  
B) Spear phishing  
C) Pretexting  
D) Tailgating  

---

**Q6.** Which port does LDAP use when transmitting data in an encrypted form?

A) 389  
B) 443  
C) 636  
D) 993  

---

**Q7.** A forensic analyst arrives at a compromised workstation. Which of the following should they collect FIRST?

A) Hard drive image  
B) Archived log files  
C) Contents of RAM  
D) Swap file  

---

**Q8.** A company's security policy states "all wireless networks must use WPA3 encryption." This is an example of which governance document type?

A) Guideline  
B) Standard  
C) Procedure  
D) Framework  

---

**Q9.** Which of the following BEST describes a honeypot?

A) A file placed on a system to detect unauthorized access  
B) A decoy system designed to attract and detect attackers  
C) A network of decoy systems for threat intelligence  
D) An encrypted file used to trap ransomware  

---

**Q10.** An organization must retain and protect all documents related to ongoing litigation and stop any automated deletion policies. What is this requirement called?

A) Chain of custody  
B) Right to audit  
C) Legal hold  
D) Data classification  

---

**Q11.** Which encryption algorithm is specifically designed for KEY EXCHANGE only and cannot be used to encrypt data?

A) RSA  
B) AES  
C) Diffie-Hellman  
D) ECC  

---

**Q12.** A data breach exposes personal data of EU citizens. Under GDPR, within how many hours must the supervisory authority be notified?

A) 24 hours  
B) 48 hours  
C) 60 days  
D) 72 hours  

---

**Q13.** A security control requires that no single employee can both initiate AND approve a financial transaction. Which principle does this implement?

A) Least privilege  
B) Need-to-know  
C) Separation of duties  
D) Dual control  

---

**Q14.** Which hashing algorithm is currently considered BROKEN and should NOT be used for security purposes?

A) SHA-256  
B) SHA-3  
C) MD5  
D) bcrypt  

---

**Q15.** During an incident response, a security team has confirmed malware on a workstation and isolated it from the network. What is the NEXT phase they should perform?

A) Recovery  
B) Post-incident review  
C) Eradication  
D) Preparation  

---

## Answer Key (for self-check)

| Q | Answer | Key Reason |
|---|--------|-----------|
| 1 | **C** | Least privilege = minimum access for job. Need-to-know is about information compartmentalization specifically. |
| 2 | **B** | SLE = $500K × 0.30 = $150K. ALE = $150K × 2 = **$300,000** |
| 3 | **B** | Legit traffic flagged as threat = False Positive. High FP rate = alert fatigue. |
| 4 | **C** | PCI DSS = payment card industry. Required for any org processing cards. |
| 5 | **C** | Creating a fake identity/scenario = **Pretexting**. Vishing = voice channel (this could be vishing too but pretexting is the technique being used — if forced to pick one, pretexting is most precise). |
| 6 | **C** | LDAPS = LDAP over SSL = port **636**. Port 389 = unencrypted LDAP. |
| 7 | **C** | Order of volatility: RAM first, then swap, then disk, then logs. |
| 8 | **B** | "Must use" = mandatory + specific = **Standard**. Guidelines say "should" not "must." |
| 9 | **B** | Honeypot = decoy SYSTEM. Honeyfile = decoy FILE. Honeynet = network of honeypots. |
| 10 | **C** | **Legal hold** = preserving evidence for litigation. Chain of custody = tracking evidence handling. |
| 11 | **C** | Diffie-Hellman = key exchange ONLY. RSA can encrypt. AES is symmetric encryption. |
| 12 | **D** | GDPR = **72 hours**. HIPAA = 60 days. Don't mix these up. |
| 13 | **C** | **Separation of duties** = no single person controls entire process. Dual control = two people simultaneously. |
| 14 | **C** | **MD5** is broken (collision attacks proven). SHA-256 and SHA-3 are current. bcrypt is fine for passwords. |
| 15 | **C** | NIST IR phases: Containment is done → next is **Eradication** (remove the threat), then Recovery. |

---

## FINAL MESSAGE

You've covered all 5 domains over 22 days. Your strong domains (D2, D3, D4) should carry you. Focus your final review hours on:

1. **Risk formulas** — SLE, ALE, ARO (they always appear)
2. **Compliance distinctions** — PCI DSS vs GDPR vs HIPAA
3. **Control types** — Preventive/Detective/Corrective/Compensating
4. **Port numbers** — SSH(22), RDP(3389), DNS(53), HTTPS(443), LDAPS(636)
5. **False positive vs false negative** — know which is more dangerous (FN)

**Score tonight's quiz, sleep well, and trust your preparation.**

Good luck tomorrow, Faisal. You've got this. 🎯

---
*Day 22 of 22 — CompTIA Security+ SY0-701 Exam Prep*
*Generated: June 29, 2026*
