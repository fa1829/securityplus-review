# Day 20 of 22 — Full Mock Exam

**📅 June 27, 2026 | 3 days until your exam (June 30)**

---

## BRIEFING

This is your full dress rehearsal. 25 questions, all domains, exam-style phrasing. Treat this like the real thing:

- **Set a timer: 45 minutes** (real exam gives ~72 seconds/question; this scales to that pace)
- Don't look anything up — commit to answers and note what felt uncertain
- The real SY0-701 has 90 questions in 90 minutes; this is your final calibration

### Domain Weighting (matches real exam + your profile)

| Domain | Real Exam % | Questions Here |
|--------|-------------|----------------|
| D1 — General Security Concepts | 12% | 5 |
| D2 — Threats, Vulnerabilities & Mitigations | 22% | 5 |
| D3 — Security Architecture | 18% | 5 |
| D4 — Security Operations | 28% | 5 |
| D5 — Program Management & Oversight | 20% | 5 |

### Watch for your known traps:
- Standards vs. Guidelines (D5)
- PCI DSS vs. GDPR scope (D5)
- False positive vs. false negative (D4)
- Pretexting vs. vishing (D2)
- Honeyfile vs. honeypot (D1)
- Least privilege vs. need-to-know (D1/D5)

---

## FULL MOCK EXAM — 25 Questions

**⏱ Start your timer now. Answer all 25, then check answers below.**

---

### DOMAIN 1 — General Security Concepts (Q1–Q5)

**Q1.** A security team deploys a fake file named `payroll_2026.xlsx` in a shared drive to detect insider threats. When accessed, it alerts the security team. What type of deception technology is this?

- A) Honeypot  
- B) Honeynet  
- C) Honeyfile  
- D) Sinkhole  

---

**Q2.** An organization requires that employees can only access data necessary for their specific job role, even if they have higher clearance. Which principle is being enforced?

- A) Least privilege  
- B) Need-to-know  
- C) Separation of duties  
- D) Job rotation  

---

**Q3.** A digital certificate is revoked after the private key is compromised. The CA publishes an updated list of revoked certificates. What is this list called?

- A) OCSP  
- B) CRL  
- C) CSR  
- D) PKI  

---

**Q4.** Which of the following is a PREVENTIVE, PHYSICAL control?

- A) Security camera  
- B) Motion sensor alert  
- C) Mantrap  
- D) Audit log  

---

**Q5.** An algorithm uses the same key for both encryption and decryption. Which type of cryptography is this?

- A) Asymmetric  
- B) Hashing  
- C) Symmetric  
- D) Elliptic curve  

---

### DOMAIN 2 — Threats, Vulnerabilities & Mitigations (Q6–Q10)

**Q6.** A threat actor calls an employee, claims to be the CEO, and requests an urgent wire transfer. The attacker researched the CEO's name and communication style in advance. What attack type is this?

- A) Vishing  
- B) Pretexting  
- C) Whaling  
- D) Business Email Compromise  

---

**Q7.** Malware infects a system and spreads to other systems on the network automatically, without any user interaction. It does not attach itself to existing files. What type of malware is this?

- A) Virus  
- B) Trojan  
- C) Worm  
- D) Rootkit  

---

**Q8.** A web application allows users to input their name into a search field. An attacker enters `' OR '1'='1` and retrieves the entire database. What vulnerability is being exploited?

- A) Cross-site scripting (XSS)  
- B) Buffer overflow  
- C) SQL injection  
- D) Race condition  

---

**Q9.** A security scanner reports that a vulnerability exists on a fully patched system. Upon investigation, no vulnerability is found. What type of result is this?

- A) True positive  
- B) False positive  
- C) True negative  
- D) False negative  

---

**Q10.** An attacker redirects a user's DNS query for a legitimate banking website to a malicious IP address. The user types the correct URL but lands on a fake site. What type of attack is this?

- A) Phishing  
- B) Vishing  
- C) Pharming  
- D) Smishing  

---

### DOMAIN 3 — Security Architecture (Q11–Q15)

**Q11.** A company hosts its CRM in a SaaS environment. A data breach occurs in the cloud provider's infrastructure. According to the shared responsibility model, who is responsible for the physical security of the servers?

- A) The company (customer)  
- B) The cloud provider  
- C) Both equally  
- D) A third-party auditor  

---

**Q12.** An organization wants to prevent lateral movement between its internal departments. Each department should only communicate with others through explicit allow-list rules. What architecture concept achieves this?

- A) SASE  
- B) DMZ  
- C) Microsegmentation  
- D) VPN concentrator  

---

**Q13.** Which protocol provides integrity and encryption for IP traffic and operates in two modes: transport and tunnel?

- A) TLS 1.3  
- B) SSH  
- C) IPSec  
- D) S/MIME  

---

**Q14.** A company accesses a third-party SaaS application and wants to enforce its own data loss prevention (DLP) policies on that app without the vendor's involvement. What tool enables this?

- A) WAF  
- B) SIEM  
- C) CASB  
- D) EDR  

---

**Q15.** An organization adopts a model where no user or device is trusted by default, access is granted per-request, and verification is continuous. What is this model called?

- A) Defense in depth  
- B) Zero Trust  
- C) Least privilege  
- D) SASE  

---

### DOMAIN 4 — Security Operations (Q16–Q20)

**Q16.** During an incident, a forensic analyst needs to collect evidence. Which source should be collected FIRST based on order of volatility?

- A) Hard drive image  
- B) Backup tapes  
- C) CPU cache and registers  
- D) Log files  

---

**Q17.** An organization experiences a ransomware attack. The IR team contains the threat, removes the malware, restores systems from backup, and documents the event. Which NIST IR phase involves restoring systems to normal operation?

- A) Containment  
- B) Eradication  
- C) Recovery  
- D) Lessons learned  

---

**Q18.** A security tool correlates logs from firewalls, endpoints, and servers, then generates an alert based on a rule that detects 10 failed logins in 60 seconds. What tool is this?

- A) EDR  
- B) SOAR  
- C) SIEM  
- D) NDR  

---

**Q19.** A vulnerability scanner finds a critical CVE on a web server. The CVSS base score is 9.8. The server is isolated on an internal network with no internet access. What should influence the final remediation priority?

- A) CVSS base score alone determines priority  
- B) The asset's network exposure reduces effective risk  
- C) A CVSS score above 9.0 always requires immediate patching  
- D) The vendor must patch it before any action is taken  

---

**Q20.** An IR team runs a scenario where they verbally walk through a simulated breach without taking any real action on systems. What type of exercise is this?

- A) Red team engagement  
- B) Penetration test  
- C) Tabletop exercise  
- D) War game  

---

### DOMAIN 5 — Program Management & Oversight (Q21–Q25)

**Q21.** A company policy states that all passwords must be at least 12 characters and include a special character. This is an example of what type of governance document?

- A) Guideline  
- B) Procedure  
- C) Standard  
- D) Policy  

---

**Q22.** An e-commerce company stores, processes, and transmits credit card data. Which compliance framework MUST they adhere to?

- A) HIPAA  
- B) GDPR  
- C) PCI DSS  
- D) FERPA  

---

**Q23.** An organization calculates that a server has a 20% chance of flooding each year. If it floods, they estimate a $50,000 loss. What is the Annual Loss Expectancy (ALE)?

- A) $50,000  
- B) $10,000  
- C) $100,000  
- D) $250,000  

---

**Q24.** A vendor agreement guarantees that a cloud provider will restore services within 4 hours of an outage. What document type contains this guarantee?

- A) MOU  
- B) NDA  
- C) BPA  
- D) SLA  

---

**Q25.** An organization accepts a risk because the cost to mitigate it exceeds the potential loss. What risk response strategy is this?

- A) Risk avoidance  
- B) Risk transfer  
- C) Risk acceptance  
- D) Risk mitigation  

---

## HOW TO SUBMIT

Reply with your answers in this format:

```
1-C, 2-B, 3-B, 4-C, 5-C, 6-B, 7-C, 8-C, 9-B, 10-C,
11-B, 12-C, 13-C, 14-C, 15-B, 16-C, 17-C, 18-C, 19-B, 20-C,
21-C, 22-C, 23-B, 24-D, 25-C
```

I'll grade every answer, explain every wrong answer with root cause, give you a domain-by-domain score, and tell you exactly what to drill on Day 21.

---

*Target: 19/25 (76%) = exam-ready. Below 17? We have specific work to do tomorrow.*

---

## ANSWER KEY *(for self-check — try not to peek!)*

<details>
<summary>🔒 Click to reveal answers after completing the exam</summary>

| Q | Answer | Concept Tested |
|---|--------|----------------|
| 1 | C | Honeyfile vs. honeypot |
| 2 | B | Need-to-know vs. least privilege |
| 3 | B | CRL vs. OCSP |
| 4 | C | Control category/type mapping |
| 5 | C | Symmetric cryptography |
| 6 | B | Pretexting vs. vishing/BEC |
| 7 | C | Worm vs. virus |
| 8 | C | SQL injection |
| 9 | B | False positive vs. true positive |
| 10 | C | Pharming vs. phishing |
| 11 | B | Shared responsibility — physical = provider |
| 12 | C | Microsegmentation |
| 13 | C | IPSec |
| 14 | C | CASB |
| 15 | B | Zero Trust |
| 16 | C | Order of volatility — CPU cache first |
| 17 | C | NIST IR Recovery phase |
| 18 | C | SIEM |
| 19 | B | CVSS + environmental context |
| 20 | C | Tabletop exercise |
| 21 | C | Standard (specific, measurable requirement) |
| 22 | C | PCI DSS = payment card data |
| 23 | B | ALE = SLE × ARO = $50,000 × 0.20 = $10,000 |
| 24 | D | SLA = service level agreement |
| 25 | C | Risk acceptance |

</details>

---

*Day 21 tomorrow: PBQ Focus — performance-based question scenarios + final weak area drill*
