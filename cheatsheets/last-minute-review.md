# Last-Minute Review — SY0-701

[← Back to README](../README.md)

One page per domain of the facts I'd want fresh in my head before walking into the exam. I wrote it in my own words, and it follows the repo's objective numbering, so each heading links to the full notes. If a line doesn't ring a bell, open the linked objective.

- [Domain 1 — General Security Concepts](#d1)
- [Domain 2 — Threats, Vulnerabilities, and Mitigations](#d2)
- [Domain 3 — Security Architecture](#d3)
- [Domain 4 — Security Operations](#d4)
- [Domain 5 — Program Management and Oversight](#d5)
- [Numbers to know cold](#numbers)

---

<a id="d1"></a>
## Domain 1 — General Security Concepts

**[1.1 Controls](../notes/D1-General-Security-Concepts.md#obj-1-1)**
1. Category = who implements it: technical, managerial, operational, physical.
2. Type = what it does: preventive, deterrent, detective, corrective, compensating, directive.
3. Writing a training policy is managerial; running the training is operational.
4. Compensating controls appear when the primary control is impossible ("legacy", "can't patch").
5. One control can be two types. A visible camera deters and detects, so answer for the purpose the question stresses.

**[1.2 Fundamentals](../notes/D1-General-Security-Concepts.md#obj-1-2)**
6. Encryption protects confidentiality, hashing protects integrity, and redundancy protects availability.
7. Non-repudiation comes from a digital signature made with the sender's private key. HMAC doesn't give it.
8. AAA runs in order: authenticate, authorize, account (log).
9. Gap analysis compares current controls with a target framework and lists what's missing.
10. In zero trust, the Policy Engine decides, the Policy Administrator carries out the decision, and the Policy Enforcement Point sits in the traffic path.
11. A vestibule (mantrap) stops tailgating, and bollards stop vehicles.
12. Honeypot = fake system, honeynet = several of them, honeyfile = fake document, honeytoken = fake credential or data.

**[1.3 Change management](../notes/D1-General-Security-Concepts.md#obj-1-3)**
13. The CAB approves changes, impact analysis predicts what breaks, and the backout plan undoes a failed change.
14. Every change needs an owner, test results, a maintenance window and updated documentation.
15. Look out for legacy apps, dependencies and restarts. They cause most of the "unexpected" outages.

**[1.4 Cryptography](../notes/D1-General-Security-Concepts.md#obj-1-4)**
16. Symmetric crypto (AES) is fast and used for bulk data. Its problem is getting the key to the other side safely.
17. Asymmetric crypto (RSA, ECC) uses a key pair. It's slow and used for key exchange and signatures.
18. To encrypt for someone, use their public key. To sign, use your own private key.
19. Diffie-Hellman only agrees a shared key. It doesn't encrypt data.
20. ECC gives the same strength with smaller keys, which suits phones and IoT.
21. MD5 and SHA-1 have known collisions. Use SHA-256 or SHA-3.
22. Salting defeats rainbow tables. Key stretching (bcrypt, PBKDF2, Argon2) slows brute force.
23. With perfect forward secrecy (ephemeral ECDHE keys), a server key stolen later can't decrypt old sessions.
24. CRL is a downloaded list, OCSP is a live query, and OCSP stapling has the server attach the answer, which is faster and more private.
25. The CSR carries your public key to the CA. The private key never leaves you.
26. A wildcard cert covers one subdomain level. A SAN cert lists several names. A self-signed cert has no third-party trust.
27. The root CA stays offline. If its key is lost, the whole chain is lost.
28. TPM is a chip in the device, HSM is an enterprise key appliance, KMS is cloud key management, and a secure enclave isolates data inside the processor.
29. Tokenization swaps data for a token that only a vault maps back, which shrinks PCI scope. Masking hides part of the value. Steganography hides that the data exists at all.
30. Key escrow means a third party keeps a copy of keys for recovery.

---

<a id="d2"></a>
## Domain 2 — Threats, Vulnerabilities, and Mitigations

**[2.1 Actors](../notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-1)**
31. Nation-states run APTs: long, stealthy and well funded, aimed at espionage or disruption.
32. Organized crime is after money (ransomware, fraud, BEC).
33. Hacktivists act for a cause (defacement, DDoS, leaks).
34. Insiders already have access. They can be malicious or simply careless.
35. Unskilled attackers use tools other people wrote. Shadow IT is staff using unapproved tech to get work done.

**[2.2 Vectors](../notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-2)**
36. Smishing = SMS, vishing = voice. Pretexting is the made-up story, whatever the channel.
37. Whaling targets executives. BEC is about redirecting payments.
38. A watering hole infects a site the targets visit. Typosquatting relies on misspelled domains. Pharming poisons DNS or the hosts file.
39. Other entry points: default credentials, open ports, unsupported (EOL) systems, USB drops and supply-chain suppliers.

**[2.3 Vulnerabilities](../notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-3)**
40. In a stack buffer overflow, too much input overwrites the return address. In an integer overflow, the arithmetic wraps around.
41. A race condition (TOC/TOU) means state changed between the check and the use.
42. SQL injection is fixed with parameterized queries.
43. Stored XSS sits on the server and hits every visitor. Reflected XSS only hits whoever clicks the crafted link.
44. VM escape means breaking out of a guest to the hypervisor.
45. Side loading means installing apps from outside the store. Jailbreaking is the iOS version of removing restrictions, rooting the Android one.
46. A zero-day has no patch yet, so behavior-based detection and defense in depth are what's left.
47. Misconfiguration (public buckets, default settings) causes more breaches than exotic exploits.

**[2.4 Indicators](../notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-4)**
48. A worm spreads by itself. A virus needs a host file and a user to run it.
49. A Trojan looks legitimate. A RAT is a Trojan with remote control.
50. A rootkit hides from the OS. Fileless malware lives in memory and PowerShell or WMI.
51. A logic bomb waits for a date or event.
52. Password spraying = one password against many accounts. Brute force = many passwords against one account. Credential stuffing = reusing leaked pairs from other sites.
53. CSRF abuses the victim's logged-in browser. SSRF makes the server fetch things for the attacker.
54. `../` in a request means directory traversal.
55. A downgrade attack forces a weaker protocol. A collision is two inputs with the same hash.
56. An evil twin copies an SSID. A rogue AP is an unauthorized AP plugged into your network.
57. Indicators to recognize: impossible travel, concurrent sessions, lockouts, gaps in logs, unexplained resource use, your data appearing on a leak site.

**[2.5 Mitigations](../notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-5)**
58. If you can't patch it, segment or isolate it.
59. An application allow list beats antivirus for kiosks and servers.
60. Hardening means disabling unused services and ports, changing defaults, and adding EDR, a host firewall and HIPS.
61. To isolate a compromised host, cut its network but leave it powered on so the evidence in memory survives.

---

<a id="d3"></a>
## Domain 3 — Security Architecture

**[3.1 Models](../notes/D3-Security-Architecture.md#obj-3-1)**
62. The customer always owns its data, identities and access settings, in IaaS, PaaS and SaaS alike.
63. IaaS customers patch the guest OS. PaaS customers manage only the app and data.
64. IaC is repeatable and scannable before deployment, but one bad template spreads its mistake everywhere.
65. Serverless means no OS to patch, so the focus moves to function permissions and inputs.
66. Containers share the host kernel, so they isolate less than VMs.
67. SDN separates the control plane from the data plane.
68. ICS/SCADA puts availability and safety first. They're often unpatchable, so segment them.
69. Centralized designs are easy to manage but are a single point of failure.

**[3.2 Infrastructure](../notes/D3-Security-Architecture.md#obj-3-2)**
70. Public servers go in the screened subnet (DMZ).
71. Fail-open favors availability. Fail-closed favors security.
72. Inline/active devices can block (IPS). Tap/passive devices only watch (IDS).
73. A jump server is the single hardened door for admins.
74. A forward proxy serves internal users going out. A reverse proxy protects the servers.
75. A WAF protects web apps from SQLi and XSS. An NGFW is application-aware. A UTM is the all-in-one box for small offices.
76. 802.1X roles: supplicant (client) → authenticator (switch/AP) → RADIUS server.
77. IPsec AH gives integrity only, ESP adds encryption. Tunnel mode wraps the whole packet.
78. SASE delivers SD-WAN plus SWG, CASB, ZTNA and FWaaS from the cloud.
79. ZTNA gives per-app access, not whole-network access the way a VPN does.

**[3.3 Data protection](../notes/D3-Security-Architecture.md#obj-3-3)**
80. Data states and their protection: at rest → FDE or DB encryption; in transit → TLS or IPsec; in use → secure enclave.
81. Data sovereignty means the data is subject to the laws of the country where it's stored.
82. Hashing is one-way, encryption is reversible with the key, masking is for display or test data, and tokenization needs a vault.
83. Data minimization: collect and keep only what you need.

**[3.4 Resilience](../notes/D3-Security-Architecture.md#obj-3-4)**
84. A hot site is ready in minutes to hours, a warm site in hours to days, a cold site in days to weeks. Cost goes the same way, hot being the most expensive.
85. Replication isn't a backup, because it copies ransomware too.
86. An incremental restore needs the full backup plus every incremental since. A differential restore needs the full plus the latest differential.
87. A tabletop is a discussion, a simulation is acted out, failover really switches over, and parallel processing runs both systems side by side.
88. A UPS covers seconds to minutes, a generator covers hours to days.
89. Geographic dispersion, platform diversity and multi-cloud all avoid a single failure taking everything down.
90. 3-2-1 backups: three copies, two media types, one offsite (plus one offline or immutable copy if you can).

---

<a id="d4"></a>
## Domain 4 — Security Operations

**[4.1 Hardening](../notes/D4-Security-Operations.md#obj-4-1)**
91. Baselines are established (CIS, STIG), deployed (GPO, MDM) and maintained (watch for drift).
92. WPA3 uses SAE, which resists offline cracking. Enterprise mode adds 802.1X/RADIUS so each user has their own credentials.
93. BYOD means the user owns the device. COPE is company-owned with personal use allowed. CYOD lets users pick from an approved list.
94. SAST reads code without running it. DAST tests the running app.
95. Cookies: `Secure` = HTTPS only, `HttpOnly` = scripts can't read it.
96. Code signing proves who published the code and that nobody changed it.

**[4.2 Assets](../notes/D4-Security-Operations.md#obj-4-2)**
97. Degaussing works on magnetic disks and tape. It does nothing to SSDs, which have to be destroyed.
98. Sanitize media you plan to reuse, destroy media you don't, and get a certificate of destruction from the vendor.
99. You can't protect what isn't in the inventory.

**[4.3 Vulnerability management](../notes/D4-Security-Operations.md#obj-4-3)**
100. A false positive reports something that isn't there. A false negative misses something that is, and that's the dangerous one.
101. Credentialed scans are more accurate. Non-credentialed scans show what an attacker sees.
102. CVE is the identifier, CVSS is the 0–10 severity score.
103. Prioritize with context: an internet-facing CVSS 9.8 comes before a lab box with the same score.
104. Rescan to confirm a fix. An exception is approved, documented and has an end date.
105. A penetration test exploits the weakness. A scan only finds it.

**[4.4 Monitoring](../notes/D4-Security-Operations.md#obj-4-4)**
106. A SIEM aggregates and correlates logs, and SOAR runs the response playbooks automatically.
107. EDR covers the endpoint. XDR correlates endpoint, network, cloud and email.
108. NetFlow is traffic metadata (who, where, how much) without the payload.
109. SCAP automates configuration and vulnerability checks.
110. Alert tuning cuts false positives so the real alerts get seen.
111. Without NTP, timestamps don't line up and correlation fails.

**[4.5 Enterprise capabilities](../notes/D4-Security-Operations.md#obj-4-5)**
112. Firewall rules are read top-down, the first match wins, and implicit deny comes last.
113. Signature IDS misses zero-days. Anomaly IDS catches more but raises more false positives.
114. Email: SPF lists who may send, DKIM signs the message, and DMARC sets the policy for failures and sends reports.
115. FIM watches critical files for changes. DLP stops sensitive data leaving.
116. NAC checks a device's posture before it joins the network. UEBA flags behavior that strays from the user's normal pattern.
117. Agent-based web filtering keeps working when users are off the network.

**[4.6 Identity and access](../notes/D4-Security-Operations.md#obj-4-6)**
118. SAML is XML-based enterprise SSO. OAuth handles authorization with tokens. OIDC adds authentication on top of OAuth.
119. Federation is trust across organizations. SSO is one login for many apps.
120. Access models: MAC uses labels, DAC lets the owner decide, RBAC uses job roles, rule-based uses conditions such as time of day, ABAC combines many attributes.
121. MFA needs different factor types. A password plus a security question is still one factor.
122. FAR is the security risk, FRR is the annoyance, and a lower CER means a more accurate biometric system.
123. PAM covers just-in-time rights, password vaulting with rotation, and session recording for admins.
124. Attestation (periodic access reviews) stops privilege creep.
125. Kerberos needs synchronized clocks. TACACS+ encrypts the whole payload and is meant for device administration.

**[4.7 Automation](../notes/D4-Security-Operations.md#obj-4-7)**
126. The benefits are speed, consistency, enforced baselines and doing more with fewer people.
127. The costs are complexity, a single point of failure, technical debt and ongoing maintenance.
128. Guard rails block non-compliant actions before they happen.

**[4.8 Incident response](../notes/D4-Security-Operations.md#obj-4-8)**
129. The order is preparation, detection, analysis, containment, eradication, recovery, lessons learned.
130. Containment stops the spread. Eradication removes the cause. Recovery restores service and keeps watching.
131. Threat hunting is proactive and assumes you're already compromised. Root cause analysis keeps it from happening again.
132. A legal hold stops deletion. Chain of custody records who handled the evidence and when.
133. Order of volatility: registers and cache → RAM → swap → disk → remote logs → backups. Capture RAM before you power off.
134. Hash the original and the image, then analyze the copy.

**[4.9 Data sources](../notes/D4-Security-Operations.md#obj-4-9)**
135. Packet captures hold the full content. NetFlow holds only the metadata.
136. Authentication logs answer "who logged in?". Firewall logs answer "was it allowed or blocked?".
137. Email headers show the real sending servers. File metadata shows when a file was created and changed.
138. Application and database logs tell you whether an injection attempt worked.

---

<a id="d5"></a>
## Domain 5 — Program Management and Oversight

**[5.1 Governance](../notes/D5-Program-Management-Oversight.md#obj-5-1)**
139. A policy states intent. A standard is a measurable rule. A procedure is numbered steps. A guideline is optional advice.
140. The AUP says what users may do with company systems. Playbooks are step-by-step incident procedures.
141. The owner is accountable for the data and sets its classification. The custodian protects it day to day. The steward looks after data quality.
142. The controller decides why personal data is processed. The processor does the work on the controller's behalf.

**[5.2 Risk](../notes/D5-Program-Management-Oversight.md#obj-5-2)**
143. SLE = AV × EF, and ALE = SLE × ARO. Always multiply.
144. Once every 5 years means ARO = 0.2. Twice a year means ARO = 2.
145. A control pays off when the drop in ALE is bigger than what the control costs each year.
146. Responses: transfer (insurance), accept (sign off), avoid (stop the activity), mitigate (add controls).
147. Appetite is how much risk you're willing to take. Tolerance is the acceptable variation around it.
148. RTO = how long until it's back. RPO = how much data you can lose. MTTR should be low and MTBF high.
149. A risk register records each risk with its owner, rating, KRIs and thresholds.

**[5.3 Third parties](../notes/D5-Program-Management-Oversight.md#obj-5-3)**
150. An SLA sets metrics and penalties. An MSA is the umbrella contract. An SOW covers one project. An MOU states intent. An MOA spells out duties. An NDA covers secrecy. A BPA sets the terms of a partnership.
151. A right-to-audit clause lets you inspect the vendor yourself.
152. Due diligence happens before you sign. Vendor monitoring happens afterwards.
153. Rules of engagement set the scope and limits of a pentest.

**[5.4 Compliance](../notes/D5-Program-Management-Oversight.md#obj-5-4)**
154. Card data falls under PCI DSS, US health data under HIPAA, EU residents' data under GDPR, US public-company finances under SOX, US banks under GLBA, and US student records under FERPA.
155. GDPR breach notification to the regulator is due within 72 hours, and individuals have the right to be forgotten.
156. PCI DSS is enforced through contracts with the card brands, not by law.
157. Due diligence is investigating. Due care is acting responsibly on an ongoing basis.
158. Consequences of non-compliance include fines, sanctions, reputational damage, lost licenses and lost contracts.

**[5.5 Audits](../notes/D5-Program-Management-Oversight.md#obj-5-5)**
159. Known environment = full information, partially known = some, unknown = none.
160. Passive recon (OSINT, DNS records) never touches the target. Active recon (Nmap) does.
161. Red team attacks, blue team defends, purple team is the two working together.
162. An attestation is the auditor's formal opinion. A self-assessment is internal preparation.

**[5.6 Awareness](../notes/D5-Program-Management-Oversight.md#obj-5-6)**
163. Phishing simulations measure click rates and report rates. Train the people who click, and thank the people who report.
164. Training happens at hire and then on a regular schedule, covering insider threats, removable media, OPSEC and remote work.

---

<a id="numbers"></a>
## Numbers to know cold

| Item | Value |
|---|---|
| Passing score | 750 / 900, max 90 questions, 90 minutes |
| Domain weights | D1 12% · D2 22% · D3 18% · D4 28% · D5 20% |
| SSH / SFTP | 22 |
| DNS | 53 |
| HTTPS | 443 |
| LDAP / LDAPS | 389 / 636 |
| SMB | 445 |
| RDP | 3389 |
| Syslog | 514 (TLS 6514) |
| SNMP | 161 / 162 (use v3) |
| Kerberos | 88 |
| RADIUS / TACACS+ | 1812–1813 / 49 |
| IKE (IPsec) | UDP 500 |
| GDPR breach notice | 72 hours |
| Five nines | 99.999% ≈ 5 minutes of downtime per year |

More ports are in [`ports-protocols.md`](ports-protocols.md).
