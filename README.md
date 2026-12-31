# Security+ SY0-701 — Concept Review Repo

My personal review kit for **CompTIA Security+ SY0-701** (passed in 2026). I built it for retention after the exam, not cramming. The notes follow the official exam outline (5 domains, 28 objectives). The question bank leans toward the areas I actually got wrong during prep.

> **Exam version note:** SY0-701 retires in English on **June 11, 2027**. **SY0-801** (V8) launched on or around **Nov 17, 2026**. It has 27 objectives, adds AI-threat content and drops governance from 20% to 14%. My certification stays valid for 3 years from the date I passed, whichever version I took. If I ever use this repo for SY0-801, I should check the new objectives first. Most of the content still carries over, but the outline changed.

## About

An exam-focused Security+ study repository covering the **CompTIA SY0-701** objectives. It combines concise domain notes, confusion-focused cheatsheets, 542 practice questions, realistic mock exams, missed-answer review, and a dependency-free Python quiz tool.

Use this repository to reinforce core cybersecurity concepts and evaluate study gaps across all five Security+ domains. It is a personal study aid, not a replacement for the official exam objectives or real practice tests.

## Contents

- [About](#about)
- [Exam outline: concepts by objective](#exam-outline--concepts-by-objective)
- [Acronyms & short explanations](#acronyms--short-explanations)
- [What's inside](#whats-inside)
- [Question bank at a glance](#question-bank-at-a-glance)
- [Using it](#using-it)
- [Honest limitations](#honest-limitations)
- [**Security engineer interview prep**](docs/interview-prep.md): 85 model answers covering 94 common interview questions, with 23 diagrams
- Cheat sheets: [**last-minute review (164 facts)**](cheatsheets/last-minute-review.md) · [my confusing pairs](cheatsheets/my-confusing-pairs.md) · [ports & protocols](cheatsheets/ports-protocols.md)

## Exam outline — concepts by objective

Each link opens that objective's section of the notes. Each domain line also links its question bank.

<!-- TOC:START -->
**[Domain 1 — General Security Concepts](notes/D1-General-Security-Concepts.md)** (12%) · [60 questions](questions/D1-questions.md)

- [1.1](notes/D1-General-Security-Concepts.md#obj-1-1) Compare and contrast various types of security controls
- [1.2](notes/D1-General-Security-Concepts.md#obj-1-2) Summarize fundamental security concepts
- [1.3](notes/D1-General-Security-Concepts.md#obj-1-3) Explain the importance of change management processes and the impact to security
- [1.4](notes/D1-General-Security-Concepts.md#obj-1-4) Explain the importance of using appropriate cryptographic solutions

**[Domain 2 — Threats, Vulnerabilities, and Mitigations](notes/D2-Threats-Vulnerabilities-Mitigations.md)** (22%) · [110 questions](questions/D2-questions.md)

- [2.1](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-1) Compare and contrast common threat actors and motivations
- [2.2](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-2) Explain common threat vectors and attack surfaces
- [2.3](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-3) Explain various types of vulnerabilities
- [2.4](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-4) Given a scenario, analyze indicators of malicious activity
- [2.5](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-5) Explain the purpose of mitigation techniques used to secure the enterprise

**[Domain 3 — Security Architecture](notes/D3-Security-Architecture.md)** (18%) · [90 questions](questions/D3-questions.md)

- [3.1](notes/D3-Security-Architecture.md#obj-3-1) Compare and contrast security implications of different architecture models
- [3.2](notes/D3-Security-Architecture.md#obj-3-2) Given a scenario, apply security principles to secure enterprise infrastructure
- [3.3](notes/D3-Security-Architecture.md#obj-3-3) Compare and contrast concepts and strategies to protect data
- [3.4](notes/D3-Security-Architecture.md#obj-3-4) Explain the importance of resilience and recovery in security architecture

**[Domain 4 — Security Operations](notes/D4-Security-Operations.md)** (28%) · [166 questions](questions/D4-questions.md)

- [4.1](notes/D4-Security-Operations.md#obj-4-1) Given a scenario, apply common security techniques to computing resources
- [4.2](notes/D4-Security-Operations.md#obj-4-2) Explain the security implications of proper hardware, software, and data asset management
- [4.3](notes/D4-Security-Operations.md#obj-4-3) Explain various activities associated with vulnerability management
- [4.4](notes/D4-Security-Operations.md#obj-4-4) Explain security alerting and monitoring concepts and tools
- [4.5](notes/D4-Security-Operations.md#obj-4-5) Given a scenario, modify enterprise capabilities to enhance security
- [4.6](notes/D4-Security-Operations.md#obj-4-6) Given a scenario, implement and maintain identity and access management
- [4.7](notes/D4-Security-Operations.md#obj-4-7) Explain the importance of automation and orchestration related to secure operations
- [4.8](notes/D4-Security-Operations.md#obj-4-8) Explain appropriate incident response activities
- [4.9](notes/D4-Security-Operations.md#obj-4-9) Given a scenario, use data sources to support an investigation

**[Domain 5 — Security Program Management and Oversight](notes/D5-Program-Management-Oversight.md)** (20%) · [116 questions](questions/D5-questions.md)

- [5.1](notes/D5-Program-Management-Oversight.md#obj-5-1) Summarize elements of effective security governance
- [5.2](notes/D5-Program-Management-Oversight.md#obj-5-2) Explain elements of the risk management process
- [5.3](notes/D5-Program-Management-Oversight.md#obj-5-3) Explain the processes associated with third-party risk assessment and management
- [5.4](notes/D5-Program-Management-Oversight.md#obj-5-4) Summarize elements of effective security compliance
- [5.5](notes/D5-Program-Management-Oversight.md#obj-5-5) Explain types and processes associated with audits and assessments
- [5.6](notes/D5-Program-Management-Oversight.md#obj-5-6) Given a scenario, implement security awareness practices
<!-- TOC:END -->

## Acronyms & short explanations

Links in the last column go to the objective where the term is explained. Edit `tools/glossary.txt` and run `python tools/build.py` to update this table.

<!-- GLOSSARY:START -->
160 terms.

| Acronym | Stands for | Short explanation | Obj |
|---|---|---|---|
| **AAA** | Authentication, Authorization, Accounting | Prove identity, grant permissions, log activity | [1.2](notes/D1-General-Security-Concepts.md#obj-1-2) |
| **ABAC** | Attribute-Based Access Control | Access decided by attributes of user, resource and environment | [4.6](notes/D4-Security-Operations.md#obj-4-6) |
| **ACL** | Access Control List | Ordered allow/deny rules on a device, file or resource | [2.5](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-5) |
| **AES** | Advanced Encryption Standard | Fast symmetric cipher (128/192/256-bit); today's standard | [1.4](notes/D1-General-Security-Concepts.md#obj-1-4) |
| **AH** | Authentication Header | IPsec protocol giving integrity and authentication, no encryption | [3.2](notes/D3-Security-Architecture.md#obj-3-2) |
| **ALE** | Annualized Loss Expectancy | Expected yearly loss: SLE × ARO | [5.2](notes/D5-Program-Management-Oversight.md#obj-5-2) |
| **APT** | Advanced Persistent Threat | Long-term, stealthy, well-funded attack campaign (often nation-state) | [2.1](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-1) |
| **ARO** | Annualized Rate of Occurrence | How often a loss event is expected per year | [5.2](notes/D5-Program-Management-Oversight.md#obj-5-2) |
| **ARP** | Address Resolution Protocol | Maps IP to MAC; ARP poisoning enables on-path attacks | [2.4](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-4) |
| **AUP** | Acceptable Use Policy | What users may and may not do with company systems | [5.1](notes/D5-Program-Management-Oversight.md#obj-5-1) |
| **AV** | Asset Value / Antivirus | Dollar value of an asset (risk math) / anti-malware software | [5.2](notes/D5-Program-Management-Oversight.md#obj-5-2) |
| **BEC** | Business Email Compromise | Spoofed or hijacked executive or vendor email used for payment fraud | [2.2](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-2) |
| **BIA** | Business Impact Analysis | Identifies critical functions and sets RTO/RPO | [5.2](notes/D5-Program-Management-Oversight.md#obj-5-2) |
| **BPA** | Business Partners Agreement | Terms for a partnership: profits, duties, decisions | [5.3](notes/D5-Program-Management-Oversight.md#obj-5-3) |
| **BYOD** | Bring Your Own Device | Employees use personal devices for work | [4.1](notes/D4-Security-Operations.md#obj-4-1) |
| **CA** | Certificate Authority | Trusted entity that signs and issues certificates | [1.4](notes/D1-General-Security-Concepts.md#obj-1-4) |
| **CAB** | Change Advisory Board | Group that reviews and approves changes | [1.3](notes/D1-General-Security-Concepts.md#obj-1-3) |
| **CASB** | Cloud Access Security Broker | Visibility and policy enforcement between users and cloud apps | [3.2](notes/D3-Security-Architecture.md#obj-3-2) |
| **CER** | Crossover Error Rate | Point where biometric FAR = FRR; lower is more accurate | [4.6](notes/D4-Security-Operations.md#obj-4-6) |
| **CIA** | Confidentiality, Integrity, Availability | Core goals of information security | [1.2](notes/D1-General-Security-Concepts.md#obj-1-2) |
| **CIS** | Center for Internet Security | Publishes CIS Benchmarks and Controls for hardening | [4.1](notes/D4-Security-Operations.md#obj-4-1) |
| **COOP** | Continuity of Operations | Keeping essential functions running during disruption | [3.4](notes/D3-Security-Architecture.md#obj-3-4) |
| **COPE** | Corporate-Owned, Personally Enabled | Company device that allows personal use | [4.1](notes/D4-Security-Operations.md#obj-4-1) |
| **CRL** | Certificate Revocation List | Periodically published list of revoked certificates | [1.4](notes/D1-General-Security-Concepts.md#obj-1-4) |
| **CSR** | Certificate Signing Request | Request (with public key) sent to a CA to get a certificate | [1.4](notes/D1-General-Security-Concepts.md#obj-1-4) |
| **CSRF** | Cross-Site Request Forgery | Tricks a logged-in user's browser into sending unwanted requests | [2.4](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-4) |
| **CVE** | Common Vulnerabilities and Exposures | Unique ID for a public vulnerability | [4.3](notes/D4-Security-Operations.md#obj-4-3) |
| **CVSS** | Common Vulnerability Scoring System | 0–10 severity score for vulnerabilities | [4.3](notes/D4-Security-Operations.md#obj-4-3) |
| **CYOD** | Choose Your Own Device | User picks from approved company-owned devices | [4.1](notes/D4-Security-Operations.md#obj-4-1) |
| **DAC** | Discretionary Access Control | Resource owner decides who gets access | [4.6](notes/D4-Security-Operations.md#obj-4-6) |
| **DAST** | Dynamic Application Security Testing | Tests a running application from the outside | [4.3](notes/D4-Security-Operations.md#obj-4-3) |
| **DDoS** | Distributed Denial of Service | Flooding a target from many sources to cause an outage | [2.4](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-4) |
| **DH / ECDHE** | Diffie-Hellman / Elliptic-Curve DH Ephemeral | Key exchange; ephemeral variant gives forward secrecy | [1.4](notes/D1-General-Security-Concepts.md#obj-1-4) |
| **DKIM** | DomainKeys Identified Mail | Cryptographic signature proving an email's domain and integrity | [4.5](notes/D4-Security-Operations.md#obj-4-5) |
| **DLP** | Data Loss Prevention | Detects and blocks sensitive data leaving the organization | [4.4](notes/D4-Security-Operations.md#obj-4-4) |
| **DMARC** | Domain-based Message Authentication, Reporting & Conformance | Email policy (none/quarantine/reject) and reports built on SPF/DKIM | [4.5](notes/D4-Security-Operations.md#obj-4-5) |
| **DMZ** | Demilitarized Zone (screened subnet) | Network zone for public-facing servers between internet and LAN | [3.2](notes/D3-Security-Architecture.md#obj-3-2) |
| **DNS / DNSSEC** | Domain Name System / DNS Security Extensions | Name resolution / signed DNS records that stop cache poisoning | [4.5](notes/D4-Security-Operations.md#obj-4-5) |
| **DoS** | Denial of Service | Making a service unavailable | [2.4](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-4) |
| **DR / DRP** | Disaster Recovery (Plan) | Restoring IT after a major disruption | [3.4](notes/D3-Security-Architecture.md#obj-3-4) |
| **EAP** | Extensible Authentication Protocol | Framework carrying auth methods in 802.1X (EAP-TLS, PEAP) | [3.2](notes/D3-Security-Architecture.md#obj-3-2) |
| **ECC** | Elliptic Curve Cryptography | Asymmetric crypto with small keys; good for mobile/IoT | [1.4](notes/D1-General-Security-Concepts.md#obj-1-4) |
| **EDR** | Endpoint Detection and Response | Endpoint telemetry, detection and remote response | [4.4](notes/D4-Security-Operations.md#obj-4-4) |
| **EF** | Exposure Factor | % of asset value lost in one event | [5.2](notes/D5-Program-Management-Oversight.md#obj-5-2) |
| **EOL** | End of Life | Product no longer supported or patched by the vendor | [2.3](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-3) |
| **ESP** | Encapsulating Security Payload | IPsec protocol giving encryption and integrity | [3.2](notes/D3-Security-Architecture.md#obj-3-2) |
| **FAR / FRR** | False Acceptance / Rejection Rate | Biometric errors: impostor accepted / legit user rejected | [4.6](notes/D4-Security-Operations.md#obj-4-6) |
| **FDE** | Full-Disk Encryption | Encrypts an entire drive (BitLocker, FileVault) | [1.4](notes/D1-General-Security-Concepts.md#obj-1-4) |
| **FIDO2** | Fast IDentity Online 2 | Phishing-resistant passwordless auth with security keys and passkeys | [4.6](notes/D4-Security-Operations.md#obj-4-6) |
| **FIM** | File Integrity Monitoring | Alerts on unauthorized changes to critical files | [4.5](notes/D4-Security-Operations.md#obj-4-5) |
| **FTP / FTPS / SFTP** | File Transfer Protocol / FTP over TLS / SSH File Transfer | Insecure file transfer and its secure replacements | [4.5](notes/D4-Security-Operations.md#obj-4-5) |
| **GDPR** | General Data Protection Regulation | EU privacy law; 72-hour breach notification | [5.4](notes/D5-Program-Management-Oversight.md#obj-5-4) |
| **GLBA** | Gramm-Leach-Bliley Act | US law protecting financial institutions' customer data | [5.4](notes/D5-Program-Management-Oversight.md#obj-5-4) |
| **GPO** | Group Policy Object | Pushes and enforces Windows settings across a domain | [4.5](notes/D4-Security-Operations.md#obj-4-5) |
| **HA** | High Availability | Design for maximum uptime (redundancy, failover) | [3.4](notes/D3-Security-Architecture.md#obj-3-4) |
| **HIPAA** | Health Insurance Portability and Accountability Act | US law protecting health information (PHI) | [5.4](notes/D5-Program-Management-Oversight.md#obj-5-4) |
| **HIPS** | Host-based Intrusion Prevention System | Blocks malicious activity on a single host | [2.5](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-5) |
| **HMAC** | Hash-based Message Authentication Code | Keyed hash: integrity + authentication, no non-repudiation | [1.4](notes/D1-General-Security-Concepts.md#obj-1-4) |
| **HSM** | Hardware Security Module | Tamper-resistant appliance for enterprise key management | [1.4](notes/D1-General-Security-Concepts.md#obj-1-4) |
| **IaaS** | Infrastructure as a Service | Provider runs hardware; customer manages OS and up | [3.1](notes/D3-Security-Architecture.md#obj-3-1) |
| **IaC** | Infrastructure as Code | Infrastructure defined in version-controlled templates | [3.1](notes/D3-Security-Architecture.md#obj-3-1) |
| **ICS** | Industrial Control System | Controls physical processes; availability and safety first | [3.1](notes/D3-Security-Architecture.md#obj-3-1) |
| **IdP** | Identity Provider | System that authenticates users for federation/SSO | [4.6](notes/D4-Security-Operations.md#obj-4-6) |
| **IDS / IPS** | Intrusion Detection / Prevention System | Alerts on attacks / blocks attacks inline | [3.2](notes/D3-Security-Architecture.md#obj-3-2) |
| **IKE** | Internet Key Exchange | Negotiates IPsec keys (UDP 500) | [3.2](notes/D3-Security-Architecture.md#obj-3-2) |
| **IoC** | Indicator of Compromise | Evidence that a system was breached | [2.4](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-4) |
| **IoT** | Internet of Things | Connected devices, often weakly secured | [3.1](notes/D3-Security-Architecture.md#obj-3-1) |
| **IPsec** | Internet Protocol Security | Encrypts/authenticates IP traffic; used for VPNs | [3.2](notes/D3-Security-Architecture.md#obj-3-2) |
| **IR / IRP** | Incident Response (Plan) | Process for handling security incidents | [4.8](notes/D4-Security-Operations.md#obj-4-8) |
| **ISAC** | Information Sharing and Analysis Center | Industry group sharing threat intelligence | [4.3](notes/D4-Security-Operations.md#obj-4-3) |
| **JIT** | Just-In-Time (access) | Temporary elevated rights that expire automatically | [4.6](notes/D4-Security-Operations.md#obj-4-6) |
| **KDC** | Key Distribution Center | Kerberos server that issues tickets | [4.6](notes/D4-Security-Operations.md#obj-4-6) |
| **KMS** | Key Management Service | Cloud service for creating and storing keys | [1.4](notes/D1-General-Security-Concepts.md#obj-1-4) |
| **KRI** | Key Risk Indicator | Metric that signals rising risk | [5.2](notes/D5-Program-Management-Oversight.md#obj-5-2) |
| **LDAP / LDAPS** | Lightweight Directory Access Protocol (over SSL) | Directory queries, port 389 / encrypted 636 | [4.6](notes/D4-Security-Operations.md#obj-4-6) |
| **MAC** | Mandatory Access Control / Media Access Control | Label-based access by the system / hardware address of a NIC | [4.6](notes/D4-Security-Operations.md#obj-4-6) |
| **MDM** | Mobile Device Management | Enforces policy, apps and remote wipe on mobile devices | [4.1](notes/D4-Security-Operations.md#obj-4-1) |
| **MFA** | Multifactor Authentication | Two or more different factor types | [4.6](notes/D4-Security-Operations.md#obj-4-6) |
| **MITM** | Man-in-the-Middle (on-path attack) | Attacker intercepts traffic between two parties | [2.4](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-4) |
| **MOA** | Memorandum of Agreement | Formal statement of each party's responsibilities | [5.3](notes/D5-Program-Management-Oversight.md#obj-5-3) |
| **MOU** | Memorandum of Understanding | Non-binding statement of intent to cooperate | [5.3](notes/D5-Program-Management-Oversight.md#obj-5-3) |
| **MSA** | Master Service Agreement | Umbrella contract for future work orders/SOWs | [5.3](notes/D5-Program-Management-Oversight.md#obj-5-3) |
| **MSP** | Managed Service Provider | Outsourced IT provider; supply-chain risk | [2.2](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-2) |
| **MTBF** | Mean Time Between Failures | Average uptime between failures (higher is better) | [5.2](notes/D5-Program-Management-Oversight.md#obj-5-2) |
| **MTTR** | Mean Time To Repair/Recover | Average time to fix (lower is better) | [5.2](notes/D5-Program-Management-Oversight.md#obj-5-2) |
| **NAC** | Network Access Control | Checks device identity/posture before it joins the network | [4.5](notes/D4-Security-Operations.md#obj-4-5) |
| **NDA** | Non-Disclosure Agreement | Contract to keep information confidential | [5.3](notes/D5-Program-Management-Oversight.md#obj-5-3) |
| **NDR** | Network Detection and Response | Analyzes network traffic for threats | [4.4](notes/D4-Security-Operations.md#obj-4-4) |
| **NGFW** | Next-Generation Firewall | Application-aware layer-7 firewall with IPS | [3.2](notes/D3-Security-Architecture.md#obj-3-2) |
| **NIST** | National Institute of Standards and Technology | US body publishing CSF, SP 800-61 (IR), etc. | [1.2](notes/D1-General-Security-Concepts.md#obj-1-2) |
| **NTP** | Network Time Protocol | Clock synchronization; vital for log correlation | [4.4](notes/D4-Security-Operations.md#obj-4-4) |
| **OAuth** | Open Authorization | Delegated authorization with tokens, no password sharing | [4.6](notes/D4-Security-Operations.md#obj-4-6) |
| **OCSP** | Online Certificate Status Protocol | Real-time certificate revocation check; stapling is faster | [1.4](notes/D1-General-Security-Concepts.md#obj-1-4) |
| **OIDC** | OpenID Connect | Authentication layer on top of OAuth 2.0 | [4.6](notes/D4-Security-Operations.md#obj-4-6) |
| **OSINT** | Open-Source Intelligence | Information from public sources | [4.3](notes/D4-Security-Operations.md#obj-4-3) |
| **OT** | Operational Technology | Hardware/software controlling physical processes (ICS) | [3.1](notes/D3-Security-Architecture.md#obj-3-1) |
| **PaaS** | Platform as a Service | Provider runs OS and runtime; customer manages app and data | [3.1](notes/D3-Security-Architecture.md#obj-3-1) |
| **PAM** | Privileged Access Management | Vaulting, JIT and recording for admin accounts | [4.6](notes/D4-Security-Operations.md#obj-4-6) |
| **PBKDF2** | Password-Based Key Derivation Function 2 | Key-stretching algorithm for password hashing | [1.4](notes/D1-General-Security-Concepts.md#obj-1-4) |
| **PCI DSS** | Payment Card Industry Data Security Standard | Contractual standard for cardholder data | [5.4](notes/D5-Program-Management-Oversight.md#obj-5-4) |
| **PE / PA / PEP** | Policy Engine / Policy Administrator / Policy Enforcement Point | Zero-trust decide / relay / enforce components | [1.2](notes/D1-General-Security-Concepts.md#obj-1-2) |
| **PFS** | Perfect Forward Secrecy | Ephemeral session keys protect past sessions | [1.4](notes/D1-General-Security-Concepts.md#obj-1-4) |
| **PHI** | Protected Health Information | Health data covered by HIPAA | [5.4](notes/D5-Program-Management-Oversight.md#obj-5-4) |
| **PII** | Personally Identifiable Information | Data that identifies a person | [3.3](notes/D3-Security-Architecture.md#obj-3-3) |
| **PIPEDA** | Personal Information Protection and Electronic Documents Act | Canada's federal private-sector privacy law | [5.4](notes/D5-Program-Management-Oversight.md#obj-5-4) |
| **PKI** | Public Key Infrastructure | CAs, certificates and policies binding keys to identities | [1.4](notes/D1-General-Security-Concepts.md#obj-1-4) |
| **RADIUS** | Remote Authentication Dial-In User Service | AAA server for network access (UDP 1812/1813) | [4.6](notes/D4-Security-Operations.md#obj-4-6) |
| **RAT** | Remote Access Trojan | Trojan giving the attacker remote control | [2.4](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-4) |
| **RBAC** | Role-Based Access Control | Permissions assigned to job roles | [4.6](notes/D4-Security-Operations.md#obj-4-6) |
| **RCA** | Root Cause Analysis | Finding the underlying cause of an incident | [4.8](notes/D4-Security-Operations.md#obj-4-8) |
| **RDP** | Remote Desktop Protocol | Windows remote desktop (TCP 3389) | [4.5](notes/D4-Security-Operations.md#obj-4-5) |
| **RoE** | Rules of Engagement | Scope and limits of a penetration test | [5.3](notes/D5-Program-Management-Oversight.md#obj-5-3) |
| **RPO** | Recovery Point Objective | Maximum acceptable data loss (time) | [5.2](notes/D5-Program-Management-Oversight.md#obj-5-2) |
| **RSA** | Rivest–Shamir–Adleman | Asymmetric algorithm for encryption and signatures | [1.4](notes/D1-General-Security-Concepts.md#obj-1-4) |
| **RTO** | Recovery Time Objective | Maximum acceptable time to restore | [5.2](notes/D5-Program-Management-Oversight.md#obj-5-2) |
| **RTOS** | Real-Time Operating System | OS with guaranteed response timing | [3.1](notes/D3-Security-Architecture.md#obj-3-1) |
| **SaaS** | Software as a Service | Provider runs the whole app; customer manages data and access | [3.1](notes/D3-Security-Architecture.md#obj-3-1) |
| **SAE** | Simultaneous Authentication of Equals | WPA3 handshake resisting offline dictionary attacks | [4.1](notes/D4-Security-Operations.md#obj-4-1) |
| **SAML** | Security Assertion Markup Language | XML-based SSO between IdP and service provider | [4.6](notes/D4-Security-Operations.md#obj-4-6) |
| **SAN** | Subject Alternative Name | Lists multiple names in one certificate | [1.4](notes/D1-General-Security-Concepts.md#obj-1-4) |
| **SASE** | Secure Access Service Edge | Cloud-delivered SD-WAN + SWG + CASB + ZTNA + FWaaS | [3.2](notes/D3-Security-Architecture.md#obj-3-2) |
| **SAST** | Static Application Security Testing | Analyzes source code without running it | [4.1](notes/D4-Security-Operations.md#obj-4-1) |
| **SCADA** | Supervisory Control and Data Acquisition | Type of ICS monitoring industrial processes | [3.1](notes/D3-Security-Architecture.md#obj-3-1) |
| **SCAP** | Security Content Automation Protocol | Standards for automated vulnerability/compliance checks | [4.4](notes/D4-Security-Operations.md#obj-4-4) |
| **SD-WAN** | Software-Defined Wide Area Network | Smart routing of branch traffic over multiple links | [3.2](notes/D3-Security-Architecture.md#obj-3-2) |
| **SDLC** | Software Development Lifecycle | Phases of building software; security built in | [5.1](notes/D5-Program-Management-Oversight.md#obj-5-1) |
| **SDN** | Software-Defined Networking | Separates control plane from data plane | [3.1](notes/D3-Security-Architecture.md#obj-3-1) |
| **SELinux** | Security-Enhanced Linux | Mandatory access control for Linux | [4.5](notes/D4-Security-Operations.md#obj-4-5) |
| **SIEM** | Security Information and Event Management | Aggregates and correlates logs, raises alerts | [4.4](notes/D4-Security-Operations.md#obj-4-4) |
| **SLA** | Service-Level Agreement | Measurable service targets with penalties | [5.3](notes/D5-Program-Management-Oversight.md#obj-5-3) |
| **SLE** | Single Loss Expectancy | Loss from one event: AV × EF | [5.2](notes/D5-Program-Management-Oversight.md#obj-5-2) |
| **SNMP** | Simple Network Management Protocol | Device monitoring (161/162); use v3 | [4.5](notes/D4-Security-Operations.md#obj-4-5) |
| **SOAR** | Security Orchestration, Automation and Response | Automates response playbooks across tools | [4.7](notes/D4-Security-Operations.md#obj-4-7) |
| **SOC** | Security Operations Center / System and Organization Controls | Monitoring team / audit report type (SOC 2) | [5.5](notes/D5-Program-Management-Oversight.md#obj-5-5) |
| **SOP** | Standard Operating Procedure | Documented routine steps | [1.3](notes/D1-General-Security-Concepts.md#obj-1-3) |
| **SOW** | Statement of Work | Deliverables, timeline and cost for one project | [5.3](notes/D5-Program-Management-Oversight.md#obj-5-3) |
| **SOX** | Sarbanes-Oxley Act | US public-company financial reporting controls | [5.4](notes/D5-Program-Management-Oversight.md#obj-5-4) |
| **SPF** | Sender Policy Framework | DNS list of servers allowed to send a domain's mail | [4.5](notes/D4-Security-Operations.md#obj-4-5) |
| **SQLi** | SQL Injection | Malicious input altering database queries | [2.3](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-3) |
| **SSH** | Secure Shell | Encrypted remote admin (TCP 22) | [4.5](notes/D4-Security-Operations.md#obj-4-5) |
| **SSO** | Single Sign-On | Log in once, access many apps | [4.6](notes/D4-Security-Operations.md#obj-4-6) |
| **SSRF** | Server-Side Request Forgery | Tricks a server into making requests for the attacker | [2.4](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-4) |
| **STIG** | Security Technical Implementation Guide | DoD hardening configuration guides | [4.1](notes/D4-Security-Operations.md#obj-4-1) |
| **SWG** | Secure Web Gateway | Filters and inspects outbound web traffic | [3.2](notes/D3-Security-Architecture.md#obj-3-2) |
| **TACACS+** | Terminal Access Controller Access-Control System Plus | AAA for device admin; TCP 49; encrypts whole payload | [4.6](notes/D4-Security-Operations.md#obj-4-6) |
| **TLS** | Transport Layer Security | Encrypts data in transit (use 1.2/1.3) | [3.2](notes/D3-Security-Architecture.md#obj-3-2) |
| **TOC/TOU** | Time-of-Check to Time-of-Use | Race condition between checking and using a resource | [2.3](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-3) |
| **TPM** | Trusted Platform Module | Motherboard chip storing keys and measuring boot | [1.4](notes/D1-General-Security-Concepts.md#obj-1-4) |
| **UEBA / UBA** | User (and Entity) Behavior Analytics | Flags deviations from normal user behavior | [4.5](notes/D4-Security-Operations.md#obj-4-5) |
| **UPS** | Uninterruptible Power Supply | Battery power for short outages | [3.4](notes/D3-Security-Architecture.md#obj-3-4) |
| **UTM** | Unified Threat Management | All-in-one security appliance for small offices | [3.2](notes/D3-Security-Architecture.md#obj-3-2) |
| **VLAN** | Virtual Local Area Network | Logical network segmentation on switches | [2.5](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-5) |
| **VPN** | Virtual Private Network | Encrypted tunnel over an untrusted network | [3.2](notes/D3-Security-Architecture.md#obj-3-2) |
| **WAF** | Web Application Firewall | Layer-7 filter protecting web apps from SQLi/XSS | [3.2](notes/D3-Security-Architecture.md#obj-3-2) |
| **WPA2 / WPA3** | Wi-Fi Protected Access 2 / 3 | Wireless security; WPA3 uses SAE | [4.1](notes/D4-Security-Operations.md#obj-4-1) |
| **XDR** | Extended Detection and Response | Correlates endpoint, network, cloud and email telemetry | [4.4](notes/D4-Security-Operations.md#obj-4-4) |
| **XSS** | Cross-Site Scripting | Injected script runs in other users' browsers (stored/reflected/DOM) | [2.3](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-3) |
| **XXE** | XML External Entity | XML parser flaw exposing files or making requests | [2.3](notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-3) |
| **ZTNA** | Zero Trust Network Access | Per-app access based on identity and posture | [3.2](notes/D3-Security-Architecture.md#obj-3-2) |
| **802.1X** | IEEE port-based network access control | Supplicant → authenticator (switch/AP) → RADIUS server | [3.2](notes/D3-Security-Architecture.md#obj-3-2) |
<!-- GLOSSARY:END -->

## What's inside

```
notes/                 Crisp notes per domain, organized by objective (1.1 … 5.6)
docs/
  interview-prep.md      Interview questions regrouped by topic, with my own answers and Mermaid diagrams
cheatsheets/
  last-minute-review.md   164 high-yield facts by objective + numbers to know (read before the exam)
  my-confusing-pairs.md   Every pair I mixed up, with the date I slipped
  ports-protocols.md      Ports + insecure→secure protocol swaps
questions/
  src/d1..d5.txt          Source of truth for the bank (one question per line)
  D1..D5-questions.md     Generated banks with collapsible answers
  scenarios-all-domains.md  Scenario questions only
  answer-key.md, coverage.md
tools/
  build.py               Validates the bank, regenerates Markdown + README outline/glossary
  glossary.txt           Source for the README acronym table
  quiz.py                Terminal quiz drill (filters, mock exam, missed-question replay)
sessions/              My original 22-day study sessions, graded mocks and tracker (Jun 2026)
resources/mine/        My own PDFs (deep study notes, prep report)
```

## Question bank at a glance

| Domain | Exam weight | Questions |
|---|---|---|
| 1 General Security Concepts | 12% | 60 |
| 2 Threats, Vulnerabilities & Mitigations | 22% | 110 |
| 3 Security Architecture | 18% | 90 |
| 4 Security Operations | 28% | 166 |
| 5 Program Management & Oversight | 20% | 116 |
| **Total** | | **542** (341 scenario-based) |

D4 and D5 are over-weighted on purpose. D4 is the biggest exam domain, and D5 was my weakest on the diagnostic (25%). Every objective has at least 7 questions; see `questions/coverage.md`.

## Using it

```bash
python tools/quiz.py                 # 20 random questions
python tools/quiz.py -n 90 --exam    # 90-question mock weighted like the real exam
python tools/quiz.py -d 5 -n 15      # one domain
python tools/quiz.py -o 4.8 -o 4.9   # specific objectives (IR + investigations)
python tools/quiz.py --scenario      # scenarios only
python tools/quiz.py --missed        # replay what I got wrong last time
```

Python 3.9+ with no dependencies. Wrong answers are saved to `.quiz_history.json` (git-ignored). A question leaves that list once I answer it correctly.

**Adding or fixing a question:** edit `questions/src/dN.txt`. Write the **correct answer first**. `build.py` shuffles the options in a fixed, repeatable way, so the answer letters stay balanced and stable. Then run `python tools/build.py` and commit the source and the generated files together.

## Honest limitations

- **These are my own practice questions, not real exam questions.** They test the objectives, but the real exam's wording and its performance-based questions (PBQs: firewall rule tables, log analysis, drag-and-drop) feel different. Use them to check concepts, not to predict a score.
- The `--exam` score out of 900 is a rough linear estimate. CompTIA's scaled scoring isn't public.
- The files in `sessions/` are the original prep notes, kept as they were, including two duplicate Day 9/11/13 versions. A few points there are simplified. Where they disagree with `notes/`, trust `notes/`.
- Third-party materials (Professor Messer notes, the purchased study notes, the practice-test PDF, the career PDF) are **not** in this repo. They're copyrighted, and the Messer notes cover the older SY0-501 exam. They stay in the parent study folder, and `.gitignore` keeps them out.

## Review loop I use

1. Read one objective in `notes/` (5 min).
2. `python tools/quiz.py -o <objective>`
3. Once a week: `--missed`, then a 30-question `--exam` mix.
4. Add any new confusion to `cheatsheets/my-confusing-pairs.md`.
