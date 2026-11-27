# Domain 4 — Security Operations

166 questions (102 scenario, 64 concept). Answers are collapsed — click **Answer** to reveal.

### 1. `D4-001` · Obj 4.1 · Scenario

A company wants every new Windows server deployed with the same hardened settings from CIS Benchmarks. First step?

- **A)** Establish a secure baseline
- **B)** Run a penetration test
- **C)** Deploy a honeypot
- **D)** Buy cyber insurance

<details><summary>Answer</summary>

**A) Establish a secure baseline** — Define the baseline, then deploy and maintain it.

</details>

### 2. `D4-002` · Obj 4.1 · MCQ

Which wireless security protocol replaces the PSK handshake with SAE?

- **A)** WPA3
- **B)** WPA2-Personal
- **C)** WPS
- **D)** WEP

<details><summary>Answer</summary>

**A) WPA3** — SAE resists offline dictionary attacks.

</details>

### 3. `D4-003` · Obj 4.1 · Scenario

An enterprise wants each Wi-Fi user to authenticate with their own AD credentials. Best configuration?

- **A)** WPA3-Personal with a shared passphrase
- **B)** WPA3-Enterprise with 802.1X/RADIUS
- **C)** WEP with MAC filtering
- **D)** Open network with captive portal

<details><summary>Answer</summary>

**B) WPA3-Enterprise with 802.1X/RADIUS** — Enterprise mode uses individual credentials.

</details>

### 4. `D4-004` · Obj 4.1 · Scenario

Before deploying APs in a new office, the team measures signal strength to avoid dead zones and leakage outside. This is:

- **A)** War driving
- **B)** Port mirroring
- **C)** Penetration testing
- **D)** Site survey producing a heat map

<details><summary>Answer</summary>

**D) Site survey producing a heat map** — Surveys plan coverage and placement.

</details>

### 5. `D4-005` · Obj 4.1 · Scenario

Employees use personal phones for work email; IT must wipe only corporate data if lost. Deployment model and tool?

- **A)** Corporate-owned kiosk
- **B)** BYOD with MDM containerization
- **C)** CYOD with no policy
- **D)** COPE without MDM

<details><summary>Answer</summary>

**B) BYOD with MDM containerization** — BYOD requires separation of corporate data.

</details>

### 6. `D4-006` · Obj 4.1 · MCQ

A model where the company owns the device but allows personal use is:

- **A)** COPE
- **B)** CYOD
- **C)** VDI
- **D)** BYOD

<details><summary>Answer</summary>

**A) COPE** — Corporate-Owned, Personally Enabled.

</details>

### 7. `D4-007` · Obj 4.1 · MCQ

Employees choose from a list of company-approved devices that the company buys. Model?

- **A)** CYOD
- **B)** COPE
- **C)** BYOD
- **D)** Shadow IT

<details><summary>Answer</summary>

**A) CYOD** — Choose Your Own Device.

</details>

### 8. `D4-008` · Obj 4.1 · Scenario

Developers want to find insecure coding patterns in source code before compiling. Technique?

- **A)** Fuzzing in production
- **B)** Penetration testing
- **C)** Static code analysis (SAST)
- **D)** Dynamic analysis (DAST)

<details><summary>Answer</summary>

**C) Static code analysis (SAST)** — SAST analyzes code without running it.

</details>

### 9. `D4-009` · Obj 4.1 · Scenario

Users must be assured that a downloaded installer came from the vendor and wasn't modified. Control?

- **A)** Code signing
- **B)** Input validation
- **C)** Secure cookies
- **D)** Sandboxing

<details><summary>Answer</summary>

**A) Code signing** — Signatures prove publisher and integrity.

</details>

### 10. `D4-010` · Obj 4.1 · Scenario

A suspicious attachment is executed in an isolated environment to observe behavior. This is:

- **A)** Allow listing
- **B)** Static analysis
- **C)** Sandboxing
- **D)** Code signing

<details><summary>Answer</summary>

**C) Sandboxing** — Sandboxes contain execution.

</details>

### 11. `D4-011` · Obj 4.1 · MCQ

Setting the Secure and HttpOnly flags on cookies helps prevent:

- **A)** Cookie theft via plaintext transmission and client-side scripts
- **B)** DNS poisoning
- **C)** SQL injection
- **D)** Buffer overflow

<details><summary>Answer</summary>

**A) Cookie theft via plaintext transmission and client-side scripts** — Secure = HTTPS only; HttpOnly = no JS access.

</details>

### 12. `D4-012` · Obj 4.1 · Scenario

A form field accepting phone numbers rejects letters and enforces length server-side. This is:

- **A)** Code signing
- **B)** Sandboxing
- **C)** Input validation
- **D)** Output encoding only

<details><summary>Answer</summary>

**C) Input validation** — Validation stops malformed and malicious input.

</details>

### 13. `D4-013` · Obj 4.1 · MCQ

Which hardening step applies to network switches?

- **A)** Enable all services
- **B)** Disable unused ports and change default credentials
- **C)** Use WEP for management
- **D)** Install antivirus on the switch

<details><summary>Answer</summary>

**B) Disable unused ports and change default credentials** — Remove unneeded exposure.

</details>

### 14. `D4-014` · Obj 4.1 · Scenario

An embedded medical device can't be hardened further. Best compensating approach?

- **A)** Install EDR on it
- **B)** Expose it to the internet for vendor support
- **C)** Jailbreak it to patch
- **D)** Network segmentation and monitoring

<details><summary>Answer</summary>

**D) Network segmentation and monitoring** — Isolate what you can't harden.

</details>

### 15. `D4-015` · Obj 4.1 · MCQ

Which tool is commonly used to push security settings to Windows domain machines?

- **A)** Group Policy
- **B)** NetFlow
- **C)** SNMP
- **D)** SPF

<details><summary>Answer</summary>

**A) Group Policy** — GPOs deploy and enforce baselines.

</details>

### 16. `D4-016` · Obj 4.1 · Scenario

A cloud team uses policy-as-code to prevent anyone from creating storage buckets without encryption. This is hardening of:

- **A)** Mobile devices
- **B)** RTOS
- **C)** Cloud infrastructure
- **D)** Wireless APs

<details><summary>Answer</summary>

**C) Cloud infrastructure** — Cloud hardening via enforced policies.

</details>

### 17. `D4-017` · Obj 4.1 · MCQ

Maintaining a secure baseline over time requires:

- **A)** Monitoring for configuration drift and updating the baseline
- **B)** Disabling logs
- **C)** Deploying it once only
- **D)** Removing MDM

<details><summary>Answer</summary>

**A) Monitoring for configuration drift and updating the baseline** — Baselines must be maintained.

</details>

### 18. `D4-018` · Obj 4.2 · Scenario

An old HDD containing PII is to be reused internally. Best action?

- **A)** Degaussing then reuse
- **B)** Physical shredding
- **C)** Quick format
- **D)** Sanitize by securely overwriting

<details><summary>Answer</summary>

**D) Sanitize by securely overwriting** — Sanitization allows reuse.

</details>

### 19. `D4-019` · Obj 4.2 · Scenario

SSDs with classified data must be disposed of permanently. Best method?

- **A)** Deleting partitions
- **B)** Quick format
- **C)** Degaussing
- **D)** Physical destruction (shredding/pulverizing)

<details><summary>Answer</summary>

**D) Physical destruction (shredding/pulverizing)** — Degaussing doesn't work on SSDs; destroy them.

</details>

### 20. `D4-020` · Obj 4.2 · MCQ

Using a strong magnetic field to erase magnetic media is:

- **A)** Pulverizing
- **B)** Encryption
- **C)** Degaussing
- **D)** Wiping

<details><summary>Answer</summary>

**C) Degaussing** — Works on HDDs/tapes, not SSDs.

</details>

### 21. `D4-021` · Obj 4.2 · Scenario

A disposal vendor shreds drives. What document should the company obtain?

- **A)** SLA
- **B)** Chain of custody form for court
- **C)** MOU
- **D)** Certificate of destruction

<details><summary>Answer</summary>

**D) Certificate of destruction** — Proves media was destroyed.

</details>

### 22. `D4-022` · Obj 4.2 · Scenario

Regulations require keeping financial records for seven years and then deleting them. This is governed by:

- **A)** Legal hold
- **B)** Acceptable use
- **C)** Change management
- **D)** Data retention policy

<details><summary>Answer</summary>

**D) Data retention policy** — Retention defines how long to keep data.

</details>

### 23. `D4-023` · Obj 4.2 · MCQ

Assigning a named owner and classification to each asset supports:

- **A)** Tokenization
- **B)** Fail-open
- **C)** Degaussing
- **D)** Accountability

<details><summary>Answer</summary>

**D) Accountability** — Ownership ensures someone is responsible.

</details>

### 24. `D4-024` · Obj 4.2 · Scenario

Auditors find 40 laptops nobody can locate. Which process failed?

- **A)** Patch management
- **B)** Key escrow
- **C)** Change approval
- **D)** Asset tracking/inventory

<details><summary>Answer</summary>

**D) Asset tracking/inventory** — Inventory and enumeration track assets.

</details>

### 25. `D4-025` · Obj 4.2 · MCQ

Security considerations during procurement include:

- **A)** Only lowest price
- **B)** Color of hardware
- **C)** Vendor security posture and supported lifecycle
- **D)** Number of USB ports only

<details><summary>Answer</summary>

**C) Vendor security posture and supported lifecycle** — Acquisition should consider security.

</details>

### 26. `D4-026` · Obj 4.2 · Scenario

Discovering all devices on the network, including unknown ones, is called:

- **A)** Attestation
- **B)** Tokenization
- **C)** Enumeration
- **D)** Degaussing

<details><summary>Answer</summary>

**C) Enumeration** — Enumeration finds assets.

</details>

### 27. `D4-027` · Obj 4.3 · Scenario

A vulnerability scan flags a vulnerability on a server, but investigation shows the patch is installed. This is a:

- **A)** True negative
- **B)** False negative
- **C)** True positive
- **D)** False positive

<details><summary>Answer</summary>

**D) False positive** — Reported but not actually present.

</details>

### 28. `D4-028` · Obj 4.3 · Scenario

A server was breached via a vulnerability the scanner never reported. This is a:

- **A)** False positive
- **B)** True negative
- **C)** False negative
- **D)** True positive

<details><summary>Answer</summary>

**C) False negative** — A real issue missed — the dangerous one.

</details>

### 29. `D4-029` · Obj 4.3 · MCQ

Which scan provides the most accurate view of missing patches on a host?

- **A)** Ping sweep
- **B)** Non-credentialed scan
- **C)** Banner grab only
- **D)** Credentialed scan

<details><summary>Answer</summary>

**D) Credentialed scan** — Credentials let the scanner inspect the system internally.

</details>

### 30. `D4-030` · Obj 4.3 · MCQ

A non-credentialed scan best represents:

- **A)** An administrator's view
- **B)** The view of an external attacker
- **C)** A code review
- **D)** A configuration audit

<details><summary>Answer</summary>

**B) The view of an external attacker** — It sees only what is exposed.

</details>

### 31. `D4-031` · Obj 4.3 · MCQ

CVSS is used to:

- **A)** Uniquely identify vulnerabilities
- **B)** Score the severity of vulnerabilities
- **C)** Encrypt traffic
- **D)** Store logs

<details><summary>Answer</summary>

**B) Score the severity of vulnerabilities** — CVSS = 0–10 severity score.

</details>

### 32. `D4-032` · Obj 4.3 · MCQ

CVE provides:

- **A)** A severity score
- **B)** A firewall rule
- **C)** A unique identifier for publicly known vulnerabilities
- **D)** A patch

<details><summary>Answer</summary>

**C) A unique identifier for publicly known vulnerabilities** — e.g., CVE-2021-44228.

</details>

### 33. `D4-033` · Obj 4.3 · Scenario

Two vulnerabilities have the same CVSS 9.8, but one is on an internet-facing server and the other on an isolated lab box. Prioritize based on:

- **A)** Alphabetical order
- **B)** Discovery date only
- **C)** Environmental factors and exposure
- **D)** Vendor name

<details><summary>Answer</summary>

**C) Environmental factors and exposure** — Context adjusts priority.

</details>

### 34. `D4-034` · Obj 4.3 · Scenario

After patching, the team runs the scanner again to confirm the fix. This is:

- **A)** Responsible disclosure
- **B)** Rescanning/validation
- **C)** Enumeration
- **D)** Exception handling

<details><summary>Answer</summary>

**B) Rescanning/validation** — Validation confirms remediation.

</details>

### 35. `D4-035` · Obj 4.3 · Scenario

A critical system can't be patched for 90 days due to vendor certification. Management formally approves the risk with an end date. This is:

- **A)** Transference
- **B)** Exception/exemption
- **C)** Rescanning
- **D)** False negative

<details><summary>Answer</summary>

**B) Exception/exemption** — Documented exception with compensating controls.

</details>

### 36. `D4-036` · Obj 4.3 · Scenario

A company pays independent researchers for reporting vulnerabilities in its app. This is:

- **A)** Bug bounty program
- **B)** Penetration test contract
- **C)** Red team exercise
- **D)** Threat hunting

<details><summary>Answer</summary>

**A) Bug bounty program** — Bug bounties reward responsible disclosure.

</details>

### 37. `D4-037` · Obj 4.3 · MCQ

An industry group that shares threat intelligence among members, such as financial institutions, is a(n):

- **A)** CASB
- **B)** CERT for one company
- **C)** SOAR
- **D)** ISAC

<details><summary>Answer</summary>

**D) ISAC** — Information Sharing and Analysis Center.

</details>

### 38. `D4-038` · Obj 4.3 · MCQ

Threat intelligence gathered from public sources like social media and news is:

- **A)** Classified
- **B)** Proprietary feed
- **C)** OSINT
- **D)** Dark web only

<details><summary>Answer</summary>

**C) OSINT** — Open-source intelligence.

</details>

### 39. `D4-039` · Obj 4.3 · Scenario

Researchers monitor criminal forums for leaked company credentials. Source type?

- **A)** CASB logs
- **B)** Dark web intelligence
- **C)** Vendor bulletin
- **D)** Internal audit

<details><summary>Answer</summary>

**B) Dark web intelligence** — Dark web monitoring.

</details>

### 40. `D4-040` · Obj 4.3 · Scenario

Testing a running web application by sending crafted requests is:

- **A)** Package monitoring
- **B)** Dynamic analysis (DAST)
- **C)** Static analysis
- **D)** Code signing

<details><summary>Answer</summary>

**B) Dynamic analysis (DAST)** — DAST tests the running app.

</details>

### 41. `D4-041` · Obj 4.3 · Scenario

Developers want alerts when a third-party library they use gets a new CVE. Approach?

- **A)** Code signing
- **B)** Package/dependency monitoring (SCA)
- **C)** Legal hold
- **D)** Full-disk encryption

<details><summary>Answer</summary>

**B) Package/dependency monitoring (SCA)** — Track vulnerabilities in dependencies.

</details>

### 42. `D4-042` · Obj 4.3 · Scenario

A vulnerability can't be patched, so the team blocks the vulnerable port at the firewall and adds IPS signatures. This is:

- **A)** Decommissioning
- **B)** Compensating controls
- **C)** False positive tuning
- **D)** Risk transference

<details><summary>Answer</summary>

**B) Compensating controls** — Alternative controls reduce risk.

</details>

### 43. `D4-043` · Obj 4.3 · MCQ

Cyber insurance as a vulnerability response is:

- **A)** Risk avoidance
- **B)** Risk transference
- **C)** Validation
- **D)** Remediation

<details><summary>Answer</summary>

**B) Risk transference** — Insurance shifts financial impact.

</details>

### 44. `D4-044` · Obj 4.3 · MCQ

Organizations' tolerance for unremediated vulnerabilities is called:

- **A)** CVSS base score
- **B)** Exposure factor
- **C)** ARO
- **D)** Risk tolerance

<details><summary>Answer</summary>

**D) Risk tolerance** — Determines acceptable residual risk.

</details>

### 45. `D4-045` · Obj 4.3 · Scenario

A pentester, authorized under rules of engagement, exploits a vulnerability to prove impact. How does this differ from a vulnerability scan?

- **A)** It only lists CVEs
- **B)** It actively exploits to validate real impact
- **C)** It requires no authorization
- **D)** It's always passive

<details><summary>Answer</summary>

**B) It actively exploits to validate real impact** — Pentests exploit; scans identify.

</details>

### 46. `D4-046` · Obj 4.4 · MCQ

A SIEM's core value is:

- **A)** Encrypting disks
- **B)** Issuing certificates
- **C)** Blocking all malware
- **D)** Aggregating and correlating logs to generate alerts

<details><summary>Answer</summary>

**D) Aggregating and correlating logs to generate alerts** — Correlation across sources.

</details>

### 47. `D4-047` · Obj 4.4 · Scenario

The SOC is overwhelmed by alerts from a rule that fires on routine admin activity. Best action?

- **A)** Ignore all alerts from that source forever
- **B)** Add more analysts only
- **C)** Disable the SIEM
- **D)** Tune the alert to reduce false positives

<details><summary>Answer</summary>

**D) Tune the alert to reduce false positives** — Alert tuning improves signal.

</details>

### 48. `D4-048` · Obj 4.4 · MCQ

SCAP is used to:

- **A)** Encrypt email
- **B)** Sign code
- **C)** Automate vulnerability and compliance checks using standardized formats
- **D)** Route WAN traffic

<details><summary>Answer</summary>

**C) Automate vulnerability and compliance checks using standardized formats** — Security Content Automation Protocol.

</details>

### 49. `D4-049` · Obj 4.4 · Scenario

Analysts need to know which internal hosts sent the most data to external IPs last week, without full packet content. Best source?

- **A)** Syslog from printers
- **B)** Antivirus logs
- **C)** NetFlow
- **D)** Full packet capture

<details><summary>Answer</summary>

**C) NetFlow** — NetFlow summarizes flows.

</details>

### 50. `D4-050` · Obj 4.4 · MCQ

SNMP traps are:

- **A)** Requests from the manager
- **B)** Encrypted backups
- **C)** Honeypots
- **D)** Unsolicited alerts sent from devices to a management station

<details><summary>Answer</summary>

**D) Unsolicited alerts sent from devices to a management station** — Devices push notifications on events.

</details>

### 51. `D4-051` · Obj 4.4 · MCQ

A monitoring agent installed on endpoints versus agentless monitoring differs in that agents:

- **A)** Provide deeper local visibility but require installation and maintenance
- **B)** Require no software
- **C)** Can't see processes
- **D)** Only scan networks

<details><summary>Answer</summary>

**A) Provide deeper local visibility but require installation and maintenance** — Trade-off of depth vs overhead.

</details>

### 52. `D4-052` · Obj 4.4 · Scenario

Logs must be retained for one year for compliance, but the SIEM keeps 30 days hot. Solution?

- **A)** Delete after 30 days
- **B)** Print them
- **C)** Disable logging
- **D)** Archive older logs to cheaper storage

<details><summary>Answer</summary>

**D) Archive older logs to cheaper storage** — Archiving meets retention cost-effectively.

</details>

### 53. `D4-053` · Obj 4.4 · Scenario

DLP detects an employee uploading a spreadsheet of SSNs to personal cloud storage and blocks it. Tool category?

- **A)** SCAP
- **B)** NetFlow
- **C)** Data loss prevention
- **D)** SIEM

<details><summary>Answer</summary>

**C) Data loss prevention** — DLP enforces data movement policies.

</details>

### 54. `D4-054` · Obj 4.4 · MCQ

Which tool correlates telemetry across endpoint, network, cloud and email into unified detections?

- **A)** EDR
- **B)** NetFlow
- **C)** Antivirus
- **D)** XDR

<details><summary>Answer</summary>

**D) XDR** — Extended Detection and Response.

</details>

### 55. `D4-055` · Obj 4.4 · Scenario

A host shows suspicious process behavior; the analyst wants to isolate it remotely and pull a process tree. Tool?

- **A)** NetFlow collector
- **B)** Vulnerability scanner
- **C)** EDR
- **D)** CASB

<details><summary>Answer</summary>

**C) EDR** — EDR provides endpoint visibility and response.

</details>

### 56. `D4-056` · Obj 4.4 · MCQ

Comparing systems to CIS or vendor benchmarks is used for:

- **A)** Certificate issuance
- **B)** Configuration compliance assessment
- **C)** Malware sandboxing
- **D)** Load balancing

<details><summary>Answer</summary>

**B) Configuration compliance assessment** — Benchmarks define secure configuration.

</details>

### 57. `D4-057` · Obj 4.4 · Scenario

A SIEM alert triggers automatic quarantine of the endpoint. This alert response is:

- **A)** Rescanning
- **B)** Quarantine
- **C)** Attestation
- **D)** Archiving

<details><summary>Answer</summary>

**B) Quarantine** — Response actions contain threats.

</details>

### 58. `D4-058` · Obj 4.4 · MCQ

Log aggregation means:

- **A)** Encrypting logs only
- **B)** Printing logs
- **C)** Deleting duplicate logs
- **D)** Collecting logs from many sources into a central location

<details><summary>Answer</summary>

**D) Collecting logs from many sources into a central location** — Centralization enables correlation.

</details>

### 59. `D4-059` · Obj 4.5 · MCQ

The rule usually placed at the bottom of a firewall ACL is:

- **A)** Log nothing
- **B)** Allow all
- **C)** Allow DNS
- **D)** Implicit deny all

<details><summary>Answer</summary>

**D) Implicit deny all** — Anything not explicitly allowed is denied.

</details>

### 60. `D4-060` · Obj 4.5 · Scenario

Firewall rules: 1) allow any to web server port 443; 2) deny 203.0.113.5 any. Traffic from 203.0.113.5 to the web server on 443 is:

- **A)** Dropped by implicit deny
- **B)** Denied by rule 2
- **C)** Allowed, because rule 1 matches first
- **D)** Logged and quarantined

<details><summary>Answer</summary>

**C) Allowed, because rule 1 matches first** — Rules process top-down; first match wins.

</details>

### 61. `D4-061` · Obj 4.5 · MCQ

Signature-based IDS is limited because it:

- **A)** Generates no alerts
- **B)** Can't detect known malware
- **C)** Requires machine learning
- **D)** Can't detect unknown (zero-day) attacks

<details><summary>Answer</summary>

**D) Can't detect unknown (zero-day) attacks** — It needs a known pattern.

</details>

### 62. `D4-062` · Obj 4.5 · MCQ

Anomaly-based IDS's main drawback is:

- **A)** Higher false positives
- **B)** Inability to detect novel attacks
- **C)** No baseline needed
- **D)** It only works offline

<details><summary>Answer</summary>

**A) Higher false positives** — Deviations from baseline aren't always malicious.

</details>

### 63. `D4-063` · Obj 4.5 · Scenario

Employees must be blocked from gambling and malware sites even when working from home. Best approach?

- **A)** Agent-based web filtering
- **B)** Port security
- **C)** NetFlow
- **D)** Centralized proxy only on-prem

<details><summary>Answer</summary>

**A) Agent-based web filtering** — Agents enforce off-network.

</details>

### 64. `D4-064` · Obj 4.5 · Scenario

An organization blocks resolution of known malicious domains for all clients. Control?

- **A)** DNS filtering
- **B)** SPF
- **C)** WAF
- **D)** NAT

<details><summary>Answer</summary>

**A) DNS filtering** — Filtering at DNS stops connections early.

</details>

### 65. `D4-065` · Obj 4.5 · MCQ

SPF allows a domain owner to:

- **A)** Encrypt email
- **B)** Specify which mail servers may send for the domain
- **C)** Set policy for failures and reports
- **D)** Sign message content

<details><summary>Answer</summary>

**B) Specify which mail servers may send for the domain** — SPF lists authorized sending IPs.

</details>

### 66. `D4-066` · Obj 4.5 · MCQ

DKIM provides:

- **A)** A cryptographic signature verifying the email wasn't altered and came from the domain
- **B)** Encryption at rest
- **C)** Policy for failures
- **D)** A list of authorized IPs

<details><summary>Answer</summary>

**A) A cryptographic signature verifying the email wasn't altered and came from the domain** — DKIM signs headers/body.

</details>

### 67. `D4-067` · Obj 4.5 · Scenario

Spoofed email using the company's domain keeps reaching customers. The company wants receivers to reject failures and send reports. Implement:

- **A)** DKIM only
- **B)** SPF only
- **C)** DMARC with p=reject
- **D)** S/MIME

<details><summary>Answer</summary>

**C) DMARC with p=reject** — DMARC sets policy and reporting on top of SPF/DKIM.

</details>

### 68. `D4-068` · Obj 4.5 · Scenario

Critical system files on a web server must generate alerts if modified. Tool?

- **A)** File integrity monitoring
- **B)** NetFlow
- **C)** Web filter
- **D)** DLP

<details><summary>Answer</summary>

**A) File integrity monitoring** — FIM detects unauthorized changes.

</details>

### 69. `D4-069` · Obj 4.5 · Scenario

Before a laptop joins the network, its patch level and AV status are checked; noncompliant devices go to a remediation VLAN. Tool?

- **A)** SIEM
- **B)** PAM
- **C)** DLP
- **D)** NAC

<details><summary>Answer</summary>

**D) NAC** — NAC enforces posture at admission.

</details>

### 70. `D4-070` · Obj 4.5 · Scenario

A user who normally downloads 50 MB per day suddenly downloads 30 GB from the file server. Which tool is best at detecting this?

- **A)** SPF
- **B)** Signature IDS
- **C)** Code signing
- **D)** UEBA

<details><summary>Answer</summary>

**D) UEBA** — User behavior analytics spots deviations.

</details>

### 71. `D4-071` · Obj 4.5 · MCQ

SELinux provides:

- **A)** Disk wiping
- **B)** Email authentication
- **C)** Mandatory access control on Linux
- **D)** Wireless encryption

<details><summary>Answer</summary>

**C) Mandatory access control on Linux** — Enforces label-based policies.

</details>

### 72. `D4-072` · Obj 4.5 · Scenario

Admins still use Telnet to manage routers. Best replacement?

- **A)** SSH
- **B)** SNMPv1
- **C)** FTP
- **D)** HTTP

<details><summary>Answer</summary>

**A) SSH** — SSH encrypts management sessions.

</details>

### 73. `D4-073` · Obj 4.5 · Scenario

A web server still accepts HTTP on port 80 for login pages. Best fix?

- **A)** Disable TLS
- **B)** Use FTP
- **C)** Use port 8080
- **D)** Redirect to HTTPS on 443 and enable HSTS

<details><summary>Answer</summary>

**D) Redirect to HTTPS on 443 and enable HSTS** — Encrypt in transit.

</details>

### 74. `D4-074` · Obj 4.5 · Scenario

Directory queries carry credentials in cleartext over port 389. Best fix?

- **A)** Use TFTP
- **B)** Use SNMP
- **C)** Disable Kerberos
- **D)** Use LDAPS on 636

<details><summary>Answer</summary>

**D) Use LDAPS on 636** — LDAPS encrypts LDAP.

</details>

### 75. `D4-075` · Obj 4.5 · Scenario

Network monitoring uses SNMPv2c community strings. Best upgrade?

- **A)** SNMPv1
- **B)** Telnet
- **C)** NetBIOS
- **D)** SNMPv3

<details><summary>Answer</summary>

**D) SNMPv3** — v3 adds authentication and encryption.

</details>

### 76. `D4-076` · Obj 4.5 · MCQ

Which port does RDP use by default?

- **A)** 22
- **B)** 443
- **C)** 3389
- **D)** 445

<details><summary>Answer</summary>

**C) 3389** — RDP = TCP 3389.

</details>

### 77. `D4-077` · Obj 4.5 · MCQ

Which port is used by SMB?

- **A)** 445
- **B)** 3306
- **C)** 139 only for HTTPS
- **D)** 25

<details><summary>Answer</summary>

**A) 445** — SMB over TCP 445.

</details>

### 78. `D4-078` · Obj 4.5 · MCQ

Syslog traditionally uses port:

- **A)** 514
- **B)** 1433
- **C)** 161
- **D)** 443

<details><summary>Answer</summary>

**A) 514** — Syslog UDP 514; TLS 6514.

</details>

### 79. `D4-079` · Obj 4.5 · Scenario

Admins need secure file transfers to replace FTP, using an existing SSH infrastructure. Best protocol?

- **A)** SFTP
- **B)** FTPS
- **C)** TFTP
- **D)** SMB 1.0

<details><summary>Answer</summary>

**A) SFTP** — SFTP runs over SSH port 22.

</details>

### 80. `D4-080` · Obj 4.5 · MCQ

DNSSEC provides:

- **A)** Load balancing
- **B)** Confidentiality of DNS queries
- **C)** Integrity and authenticity of DNS records
- **D)** Faster DNS

<details><summary>Answer</summary>

**C) Integrity and authenticity of DNS records** — It signs records; doesn't encrypt.

</details>

### 81. `D4-081` · Obj 4.5 · Scenario

A screened subnet hosts the company mail relay. Which firewall rule is appropriate?

- **A)** Deny all to the DMZ including mail
- **B)** Allow inbound RDP from any
- **C)** Allow inbound TCP 25 to the relay only
- **D)** Allow all inbound to the LAN

<details><summary>Answer</summary>

**C) Allow inbound TCP 25 to the relay only** — Open only required ports to specific hosts.

</details>

### 82. `D4-082` · Obj 4.5 · MCQ

URL scanning and reputation-based blocking are features of:

- **A)** SNMP
- **B)** Web filtering
- **C)** Port security
- **D)** Key escrow

<details><summary>Answer</summary>

**B) Web filtering** — Filters evaluate destination reputation.

</details>

### 83. `D4-083` · Obj 4.6 · Scenario

A new hire needs access on day one, and a departing employee's access must end at termination. Which processes cover this?

- **A)** Provisioning and de-provisioning
- **B)** Attestation and auditing
- **C)** Key rotation
- **D)** Federation and SSO

<details><summary>Answer</summary>

**A) Provisioning and de-provisioning** — Lifecycle management of accounts.

</details>

### 84. `D4-084` · Obj 4.6 · Scenario

Users log in once and access email, HR and CRM without re-authenticating. This is:

- **A)** Federation between two companies only
- **B)** Password vaulting
- **C)** Single sign-on
- **D)** MFA

<details><summary>Answer</summary>

**C) Single sign-on** — SSO reduces repeated logins.

</details>

### 85. `D4-085` · Obj 4.6 · Scenario

A university's students access a partner library's portal using their own university credentials. This is:

- **A)** PAM
- **B)** Rule-based access
- **C)** Local accounts
- **D)** Federation

<details><summary>Answer</summary>

**D) Federation** — Trust between separate organizations.

</details>

### 86. `D4-086` · Obj 4.6 · MCQ

SAML uses which format to exchange assertions?

- **A)** JSON Web Tokens only
- **B)** XML
- **C)** YAML
- **D)** CSV

<details><summary>Answer</summary>

**B) XML** — SAML assertions are XML.

</details>

### 87. `D4-087` · Obj 4.6 · Scenario

A mobile app wants to access a user's Google Calendar without receiving the user's password. Protocol?

- **A)** OAuth
- **B)** LDAP
- **C)** Kerberos
- **D)** RADIUS

<details><summary>Answer</summary>

**A) OAuth** — OAuth delegates authorization via tokens.

</details>

### 88. `D4-088` · Obj 4.6 · MCQ

OpenID Connect adds what to OAuth 2.0?

- **A)** An authentication (identity) layer
- **B)** Network access control
- **C)** Encryption at rest
- **D)** Password vaulting

<details><summary>Answer</summary>

**A) An authentication (identity) layer** — OIDC provides ID tokens.

</details>

### 89. `D4-089` · Obj 4.6 · MCQ

Which access control model uses security labels and clearances enforced by the system?

- **A)** MAC
- **B)** ABAC
- **C)** RBAC
- **D)** DAC

<details><summary>Answer</summary>

**A) MAC** — Mandatory access control.

</details>

### 90. `D4-090` · Obj 4.6 · MCQ

Under DAC, who determines access to a file?

- **A)** A time-of-day rule
- **B)** The data owner
- **C)** The system administrator only
- **D)** Classification labels

<details><summary>Answer</summary>

**B) The data owner** — Discretionary = owner's discretion.

</details>

### 91. `D4-091` · Obj 4.6 · Scenario

All nurses get the same EHR permissions because of their job function. Model?

- **A)** DAC
- **B)** MAC
- **C)** RBAC
- **D)** Rule-based

<details><summary>Answer</summary>

**C) RBAC** — Role-based access.

</details>

### 92. `D4-092` · Obj 4.6 · Scenario

Access is granted only if the user is in Finance, on a managed device, in Canada, during business hours. Model?

- **A)** ABAC
- **B)** DAC
- **C)** MAC
- **D)** RBAC

<details><summary>Answer</summary>

**A) ABAC** — Attribute-based policies combine multiple attributes.

</details>

### 93. `D4-093` · Obj 4.6 · Scenario

Contractors can only log in between 8 AM and 6 PM. This is:

- **A)** Attestation
- **B)** Time-of-day restriction (rule-based)
- **C)** Federation
- **D)** MAC

<details><summary>Answer</summary>

**B) Time-of-day restriction (rule-based)** — Rules based on conditions.

</details>

### 94. `D4-094` · Obj 4.6 · Scenario

Each quarter, managers review and confirm their staff's access rights. This is:

- **A)** Identity proofing
- **B)** Provisioning
- **C)** Access attestation/recertification
- **D)** Federation

<details><summary>Answer</summary>

**C) Access attestation/recertification** — Periodic review prevents privilege creep.

</details>

### 95. `D4-095` · Obj 4.6 · Scenario

Before issuing credentials, the bank verifies a new customer's government ID. This is:

- **A)** Identity proofing
- **B)** Authorization
- **C)** Accounting
- **D)** Federation

<details><summary>Answer</summary>

**A) Identity proofing** — Confirming a person is who they claim.

</details>

### 96. `D4-096` · Obj 4.6 · Scenario

A login requires a password and a security question. Is this MFA?

- **A)** No, both are something you know
- **B)** Yes, because the question changes
- **C)** Yes, two factors
- **D)** Only if over TLS

<details><summary>Answer</summary>

**A) No, both are something you know** — Same factor type twice isn't MFA.

</details>

### 97. `D4-097` · Obj 4.6 · Scenario

A login requires a password and a code from an authenticator app. Factors?

- **A)** Something you are and something you know
- **B)** Something you know and something you have
- **C)** Two things you know
- **D)** Somewhere you are and something you have

<details><summary>Answer</summary>

**B) Something you know and something you have** — App on a phone = possession.

</details>

### 98. `D4-098` · Obj 4.6 · MCQ

A fingerprint is which factor?

- **A)** Something you are
- **B)** Something you have
- **C)** Something you know
- **D)** Somewhere you are

<details><summary>Answer</summary>

**A) Something you are** — Biometrics = inherence.

</details>

### 99. `D4-099` · Obj 4.6 · Scenario

Access is denied when login originates outside the corporate geofence. Factor used?

- **A)** Somewhere you are
- **B)** Something you know
- **C)** Something you are
- **D)** Something you have

<details><summary>Answer</summary>

**A) Somewhere you are** — Location factor.

</details>

### 100. `D4-100` · Obj 4.6 · MCQ

In biometrics, the point where FAR equals FRR is the:

- **A)** Crossover error rate
- **B)** False acceptance rate
- **C)** Failure to enroll rate
- **D)** Threshold of entropy

<details><summary>Answer</summary>

**A) Crossover error rate** — Lower CER = more accurate.

</details>

### 101. `D4-101` · Obj 4.6 · MCQ

A high false acceptance rate in biometrics means:

- **A)** Enrollment failed
- **B)** Legitimate users are rejected
- **C)** Unauthorized users are accepted (security risk)
- **D)** The system is too strict

<details><summary>Answer</summary>

**C) Unauthorized users are accepted (security risk)** — FAR is the security-critical error.

</details>

### 102. `D4-102` · Obj 4.6 · MCQ

FIDO2 security keys support:

- **A)** Plaintext credentials
- **B)** Phishing-resistant passwordless authentication
- **C)** SMS codes only
- **D)** Password reuse

<details><summary>Answer</summary>

**B) Phishing-resistant passwordless authentication** — Public-key based auth bound to origin.

</details>

### 103. `D4-103` · Obj 4.6 · MCQ

Current password best practice emphasizes:

- **A)** 8-character maximum
- **B)** Writing passwords on monitors
- **C)** Longer passphrases and checking against breached lists over forced complexity rotation
- **D)** Changing passwords every 7 days

<details><summary>Answer</summary>

**C) Longer passphrases and checking against breached lists over forced complexity rotation** — Length beats complexity.

</details>

### 104. `D4-104` · Obj 4.6 · Scenario

Admins check out the domain admin password from a vault, which is rotated after each use and sessions are recorded. Solution?

- **A)** Privileged access management
- **B)** DLP
- **C)** NAC
- **D)** SSO

<details><summary>Answer</summary>

**A) Privileged access management** — PAM controls privileged accounts.

</details>

### 105. `D4-105` · Obj 4.6 · Scenario

An engineer receives admin rights only for the two-hour change window, then they are revoked automatically. This is:

- **A)** Just-in-time permissions
- **B)** Role explosion
- **C)** Standing privileges
- **D)** Federation

<details><summary>Answer</summary>

**A) Just-in-time permissions** — JIT reduces standing privilege.

</details>

### 106. `D4-106` · Obj 4.6 · MCQ

Credentials that are generated for a single session and then expire are:

- **A)** Default credentials
- **B)** Ephemeral credentials
- **C)** Static keys
- **D)** Shared credentials

<details><summary>Answer</summary>

**B) Ephemeral credentials** — Short-lived credentials reduce exposure.

</details>

### 107. `D4-107` · Obj 4.6 · Scenario

A help desk needs to ensure admins can't use the same privileged password indefinitely. Feature?

- **A)** Longer screen lock
- **B)** Guest accounts
- **C)** Password vaulting with automatic rotation
- **D)** Password hints

<details><summary>Answer</summary>

**C) Password vaulting with automatic rotation** — PAM vaulting rotates secrets.

</details>

### 108. `D4-108` · Obj 4.6 · MCQ

Which protocol is commonly used for directory lookups in identity systems?

- **A)** SNMP
- **B)** LDAP
- **C)** SMTP
- **D)** SIP

<details><summary>Answer</summary>

**B) LDAP** — LDAP queries directories like AD.

</details>

### 109. `D4-109` · Obj 4.6 · Scenario

A company's IAM must work across cloud apps from multiple vendors using standard protocols. Concern?

- **A)** Degaussing
- **B)** Interoperability
- **C)** Data sovereignty
- **D)** Fail-open

<details><summary>Answer</summary>

**B) Interoperability** — Standards like SAML/OIDC/SCIM enable interoperability.

</details>

### 110. `D4-110` · Obj 4.6 · Scenario

Users accumulate permissions as they change roles over years. This problem is:

- **A)** Least privilege
- **B)** Job rotation
- **C)** Separation of duties
- **D)** Privilege creep

<details><summary>Answer</summary>

**D) Privilege creep** — Fix with attestation and de-provisioning.

</details>

### 111. `D4-111` · Obj 4.7 · Scenario

New hires automatically get accounts, groups, and a laptop ticket from an HR system trigger. Benefit?

- **A)** No need for policy
- **B)** Single point of failure eliminated entirely
- **C)** Efficiency and consistent provisioning
- **D)** Increased technical debt

<details><summary>Answer</summary>

**C) Efficiency and consistent provisioning** — Automation speeds and standardizes.

</details>

### 112. `D4-112` · Obj 4.7 · MCQ

A key risk of heavy automation is:

- **A)** Inconsistent configurations
- **B)** More manual errors
- **C)** A single point of failure and complexity
- **D)** Slower reaction time

<details><summary>Answer</summary>

**C) A single point of failure and complexity** — If automation breaks, everything breaks.

</details>

### 113. `D4-113` · Obj 4.7 · Scenario

Guard rails in cloud automation prevent developers from deploying public databases. This use case is:

- **A)** Enforcing baselines with guard rails
- **B)** Escalation
- **C)** Threat hunting
- **D)** Ticket creation

<details><summary>Answer</summary>

**A) Enforcing baselines with guard rails** — Guard rails block noncompliant actions.

</details>

### 114. `D4-114` · Obj 4.7 · MCQ

SOAR platforms primarily:

- **A)** Encrypt disks
- **B)** Replace firewalls
- **C)** Automate response playbooks across tools
- **D)** Store certificates

<details><summary>Answer</summary>

**C) Automate response playbooks across tools** — Orchestration and automated response.

</details>

### 115. `D4-115` · Obj 4.7 · Scenario

A phishing report automatically triggers URL detonation, mailbox search and deletion of matching emails. Technology?

- **A)** SOAR playbook
- **B)** SCAP
- **C)** DLP
- **D)** NetFlow

<details><summary>Answer</summary>

**A) SOAR playbook** — Automated orchestration.

</details>

### 116. `D4-116` · Obj 4.7 · MCQ

Automation acting as a "workforce multiplier" means:

- **A)** Fewer analysts can handle more work
- **B)** Alerts are ignored
- **C)** Response is slower
- **D)** More staff are needed

<details><summary>Answer</summary>

**A) Fewer analysts can handle more work** — Automation scales staff capacity.

</details>

### 117. `D4-117` · Obj 4.7 · MCQ

Quick, unmaintained automation scripts that later become hard to support create:

- **A)** Guard rails
- **B)** Attestation
- **C)** Baselines
- **D)** Technical debt

<details><summary>Answer</summary>

**D) Technical debt** — Shortcuts accrue future cost.

</details>

### 118. `D4-118` · Obj 4.7 · Scenario

CI pipeline automatically runs security tests on every commit. Use case?

- **A)** Legal hold
- **B)** Continuous integration and testing
- **C)** Decommissioning
- **D)** Ticket escalation

<details><summary>Answer</summary>

**B) Continuous integration and testing** — Shift-left security.

</details>

### 119. `D4-119` · Obj 4.7 · Scenario

A critical alert unacknowledged for 15 minutes automatically pages the on-call manager. Use case?

- **A)** Enabling services
- **B)** Guard rails
- **C)** Escalation
- **D)** Provisioning

<details><summary>Answer</summary>

**C) Escalation** — Automated escalation.

</details>

### 120. `D4-120` · Obj 4.7 · MCQ

Integrating tools through APIs supports automation by:

- **A)** Allowing systems to exchange data and trigger actions
- **B)** Eliminating policies
- **C)** Replacing encryption
- **D)** Removing all need for logging

<details><summary>Answer</summary>

**A) Allowing systems to exchange data and trigger actions** — APIs connect the toolchain.

</details>

### 121. `D4-121` · Obj 4.8 · MCQ

Per CompTIA, which incident response phase comes immediately after detection?

- **A)** Recovery
- **B)** Analysis
- **C)** Eradication
- **D)** Containment

<details><summary>Answer</summary>

**B) Analysis** — Preparation → Detection → Analysis → Containment → Eradication → Recovery → Lessons learned.

</details>

### 122. `D4-122` · Obj 4.8 · Scenario

Ransomware is spreading; the analyst disconnects affected VLANs from the core switch. Phase?

- **A)** Lessons learned
- **B)** Eradication
- **C)** Recovery
- **D)** Containment

<details><summary>Answer</summary>

**D) Containment** — Stop the spread first.

</details>

### 123. `D4-123` · Obj 4.8 · Scenario

After containment, the team removes malware and closes the exploited vulnerability. Phase?

- **A)** Recovery
- **B)** Analysis
- **C)** Preparation
- **D)** Eradication

<details><summary>Answer</summary>

**D) Eradication** — Eradication removes the root cause.

</details>

### 124. `D4-124` · Obj 4.8 · Scenario

Systems are restored from clean backups and monitored before returning to production. Phase?

- **A)** Eradication
- **B)** Detection
- **C)** Containment
- **D)** Recovery

<details><summary>Answer</summary>

**D) Recovery** — Recovery returns to normal operations.

</details>

### 125. `D4-125` · Obj 4.8 · Scenario

Two weeks after an incident, the team meets to identify what went wrong and update the playbook. Phase?

- **A)** Containment
- **B)** Lessons learned
- **C)** Preparation
- **D)** Analysis

<details><summary>Answer</summary>

**B) Lessons learned** — Post-incident review.

</details>

### 126. `D4-126` · Obj 4.8 · Scenario

Creating playbooks, training staff and deploying logging before any incident is:

- **A)** Preparation
- **B)** Detection
- **C)** Recovery
- **D)** Lessons learned

<details><summary>Answer</summary>

**A) Preparation** — Preparation happens first.

</details>

### 127. `D4-127` · Obj 4.8 · Scenario

Analysts proactively search logs for signs of a known APT's techniques without any alert. This is:

- **A)** Tabletop exercise
- **B)** Threat hunting
- **C)** Rescanning
- **D)** Incident containment

<details><summary>Answer</summary>

**B) Threat hunting** — Hunting assumes compromise and seeks it.

</details>

### 128. `D4-128` · Obj 4.8 · MCQ

Identifying the underlying cause of an incident to prevent recurrence is:

- **A)** Legal hold
- **B)** Triage
- **C)** Root cause analysis
- **D)** Containment

<details><summary>Answer</summary>

**C) Root cause analysis** — RCA feeds lessons learned.

</details>

### 129. `D4-129` · Obj 4.8 · Scenario

Litigation is expected; legal instructs IT to stop deleting relevant emails. This is a:

- **A)** Legal hold
- **B)** Chain of custody
- **C)** E-discovery
- **D)** Data retention purge

<details><summary>Answer</summary>

**A) Legal hold** — Legal hold preserves potential evidence.

</details>

### 130. `D4-130` · Obj 4.8 · Scenario

A forensic analyst records every person who handled a seized drive, with dates and signatures. This is:

- **A)** Preservation only
- **B)** Legal hold
- **C)** Chain of custody
- **D)** Acquisition

<details><summary>Answer</summary>

**C) Chain of custody** — Documented handling proves evidence integrity.

</details>

### 131. `D4-131` · Obj 4.8 · Scenario

Evidence was imaged and hashed, but there is no record of who handled the drive between seizure and the lab. The defense challenges it. What is missing?

- **A)** Order of volatility
- **B)** Backout plan
- **C)** Chain of custody documentation
- **D)** Legal hold notice

<details><summary>Answer</summary>

**C) Chain of custody documentation** — Gaps in custody undermine admissibility.

</details>

### 132. `D4-132` · Obj 4.8 · MCQ

According to order of volatility, which should be collected first?

- **A)** RAM
- **B)** Disk
- **C)** CPU registers and cache
- **D)** Archived backups

<details><summary>Answer</summary>

**C) CPU registers and cache** — Most volatile first: registers/cache, then RAM.

</details>

### 133. `D4-133` · Obj 4.8 · Scenario

An analyst arrives at a live compromised server. Collect which first?

- **A)** Memory (RAM) contents
- **B)** Remote syslog
- **C)** Backup tapes
- **D)** Disk image

<details><summary>Answer</summary>

**A) Memory (RAM) contents** — RAM is lost on power-off (registers/cache are rarely practical).

</details>

### 134. `D4-134` · Obj 4.8 · MCQ

Which is the LEAST volatile data source?

- **A)** Archival backups
- **B)** Swap file
- **C)** RAM
- **D)** Running processes

<details><summary>Answer</summary>

**A) Archival backups** — Backups persist longest.

</details>

### 135. `D4-135` · Obj 4.8 · Scenario

Before analysis, the investigator computes SHA-256 of the original drive and the image. Purpose?

- **A)** Compress the image
- **B)** Remove malware
- **C)** Prove the image is an exact, unaltered copy
- **D)** Encrypt the evidence

<details><summary>Answer</summary>

**C) Prove the image is an exact, unaltered copy** — Matching hashes verify integrity.

</details>

### 136. `D4-136` · Obj 4.8 · MCQ

Searching, collecting and producing electronic records for legal proceedings is:

- **A)** Root cause analysis
- **B)** Threat hunting
- **C)** E-discovery
- **D)** Data masking

<details><summary>Answer</summary>

**C) E-discovery** — Electronic discovery.

</details>

### 137. `D4-137` · Obj 4.8 · Scenario

The IR team conducts a discussion-based walkthrough of a ransomware scenario with executives. This is a:

- **A)** Tabletop exercise
- **B)** Failover test
- **C)** Penetration test
- **D)** Simulation

<details><summary>Answer</summary>

**A) Tabletop exercise** — Tabletops validate plans through discussion.

</details>

### 138. `D4-138` · Obj 4.8 · Scenario

A realistic exercise where the red team actually launches phishing and the blue team responds live is a:

- **A)** Audit
- **B)** Walkthrough review
- **C)** Simulation
- **D)** Tabletop

<details><summary>Answer</summary>

**C) Simulation** — Simulations involve hands-on activity.

</details>

### 139. `D4-139` · Obj 4.8 · MCQ

Forensic analysis should be performed on:

- **A)** A live production server
- **B)** An unhashed export
- **C)** The original drive
- **D)** A verified copy (image) of the evidence

<details><summary>Answer</summary>

**D) A verified copy (image) of the evidence** — Preserve the original.

</details>

### 140. `D4-140` · Obj 4.8 · Scenario

During analysis the team classifies the incident severity and decides who to notify. This activity is:

- **A)** Lessons learned
- **B)** Eradication
- **C)** Triage within analysis
- **D)** Recovery

<details><summary>Answer</summary>

**C) Triage within analysis** — Triage prioritizes incidents.

</details>

### 141. `D4-141` · Obj 4.8 · MCQ

Incident response training is important because:

- **A)** Staff need to know roles and procedures before an incident
- **B)** It replaces playbooks
- **C)** It is only for executives
- **D)** It eliminates the need for containment

<details><summary>Answer</summary>

**A) Staff need to know roles and procedures before an incident** — Prepared people respond faster.

</details>

### 142. `D4-142` · Obj 4.8 · Scenario

A forensic report is written summarizing findings, timeline and methods for management and legal. This is:

- **A)** Acquisition
- **B)** Reporting
- **C)** Preservation
- **D)** Legal hold

<details><summary>Answer</summary>

**B) Reporting** — Reporting communicates outcomes.

</details>

### 143. `D4-143` · Obj 4.8 · MCQ

Keeping evidence in a secure, unaltered state (write blockers, sealed bags) is:

- **A)** Root cause analysis
- **B)** E-discovery
- **C)** Attestation
- **D)** Preservation

<details><summary>Answer</summary>

**D) Preservation** — Preservation protects integrity.

</details>

### 144. `D4-144` · Obj 4.9 · Scenario

An analyst needs to see the exact payload a compromised host sent to a C2 server. Best data source?

- **A)** Packet capture
- **B)** Firewall allow logs
- **C)** Vulnerability scan
- **D)** NetFlow

<details><summary>Answer</summary>

**A) Packet capture** — Only PCAP contains full content.

</details>

### 145. `D4-145` · Obj 4.9 · Scenario

To determine which user logged into a Windows server at 2 AM, check:

- **A)** Web proxy logs
- **B)** Windows Security event logs
- **C)** NetFlow records
- **D)** DNS logs

<details><summary>Answer</summary>

**B) Windows Security event logs** — Authentication events are in OS security logs.

</details>

### 146. `D4-146` · Obj 4.9 · Scenario

The analyst wants to know if a blocked outbound connection to a malicious IP was attempted. Best source?

- **A)** Application logs
- **B)** Certificate logs
- **C)** Vulnerability scan
- **D)** Firewall logs

<details><summary>Answer</summary>

**D) Firewall logs** — Firewall logs record allowed/denied connections.

</details>

### 147. `D4-147` · Obj 4.9 · Scenario

An IPS alert shows SQL injection attempts against the web app. To confirm whether queries succeeded, check:

- **A)** NetFlow only
- **B)** Printer logs
- **C)** Badge reader logs
- **D)** Application/web server and database logs

<details><summary>Answer</summary>

**D) Application/web server and database logs** — App logs show how requests were handled.

</details>

### 148. `D4-148` · Obj 4.9 · Scenario

An email's true sending server must be identified. Best source?

- **A)** Email headers (metadata)
- **B)** Firewall rule base
- **C)** Asset inventory
- **D)** CVSS score

<details><summary>Answer</summary>

**A) Email headers (metadata)** — Headers contain routing data.

</details>

### 149. `D4-149` · Obj 4.9 · Scenario

A document claims to be written in 2019, but the analyst suspects it was created recently. Check:

- **A)** SNMP traps
- **B)** SPF records
- **C)** NetFlow
- **D)** File metadata

<details><summary>Answer</summary>

**D) File metadata** — Metadata includes creation/modification times.

</details>

### 150. `D4-150` · Obj 4.9 · Scenario

The CISO wants a real-time view of open critical vulnerabilities and incidents trending over time. Best source?

- **A)** Raw syslog
- **B)** Badge logs
- **C)** Packet captures
- **D)** Dashboards

<details><summary>Answer</summary>

**D) Dashboards** — Dashboards summarize for oversight.

</details>

### 151. `D4-151` · Obj 4.9 · Scenario

An endpoint log shows a process launched by a user downloading a file from an unusual domain. Which log type is this?

- **A)** IPS log
- **B)** Firewall log
- **C)** Network log
- **D)** Endpoint log

<details><summary>Answer</summary>

**D) Endpoint log** — Endpoint/EDR logs record process activity.

</details>

### 152. `D4-152` · Obj 4.9 · Scenario

A vulnerability scan report showed the exploited server was missing a patch for 60 days. How does this support the investigation?

- **A)** It explains the likely entry vector and timeline
- **B)** It replaces chain of custody
- **C)** It shows the payload content
- **D)** It proves who the attacker was

<details><summary>Answer</summary>

**A) It explains the likely entry vector and timeline** — Scan data contextualizes the breach.

</details>

### 153. `D4-153` · Obj 4.9 · Scenario

An analyst correlates VPN logs with badge access to show a user was physically in the office while their VPN account was active from overseas. This indicates:

- **A)** Compromised credentials
- **B)** Normal remote work
- **C)** False positive in badge logs
- **D)** Shadow IT

<details><summary>Answer</summary>

**A) Compromised credentials** — Conflicting sources reveal misuse.

</details>

### 154. `D4-154` · Obj 4.9 · MCQ

Which data source records communications metadata such as source, destination, ports and byte counts but not payload?

- **A)** Packet capture
- **B)** Memory dump
- **C)** Disk image
- **D)** NetFlow

<details><summary>Answer</summary>

**D) NetFlow** — Flow data is metadata.

</details>

### 155. `D4-155` · Obj 4.9 · Scenario

Automated weekly reports show failed logins rising steadily on the VPN. This data source supports:

- **A)** Recovering deleted files
- **B)** Proving malware family
- **C)** Identifying a trend such as an ongoing brute-force campaign
- **D)** Showing packet payloads

<details><summary>Answer</summary>

**C) Identifying a trend such as an ongoing brute-force campaign** — Automated reports reveal patterns.

</details>

### 156. `D4-156` · Obj 4.9 · Scenario

An analyst checks the OS-specific security log on a Linux server for sudo usage. Which file is typical?

- **A)** /var/www/html
- **B)** /etc/passwd
- **C)** /var/log/auth.log (or secure)
- **D)** /boot/grub

<details><summary>Answer</summary>

**C) /var/log/auth.log (or secure)** — Linux authentication events.

</details>

### 157. `D4-157` · Obj 4.9 · Scenario

An IDS log shows the same signature hits at 03:00 daily from a backup server. Most likely?

- **A)** A worm outbreak
- **B)** A benign process triggering a false positive to tune
- **C)** Impossible travel
- **D)** An APT

<details><summary>Answer</summary>

**B) A benign process triggering a false positive to tune** — Recurring predictable hits suggest a tuning need.

</details>

### 158. `D4-158` · Obj 4.1 · Scenario

A kiosk must only run a single browser application and nothing else. Best technique?

- **A)** Application allow listing (kiosk mode)
- **B)** Sandboxing user files
- **C)** DNS filtering
- **D)** Antivirus

<details><summary>Answer</summary>

**A) Application allow listing (kiosk mode)** — Restrict to approved application.

</details>

### 159. `D4-159` · Obj 4.4 · MCQ

Antivirus that relies on signatures is least effective against:

- **A)** Polymorphic or new malware
- **B)** EICAR test file
- **C)** Known worms
- **D)** Known trojans

<details><summary>Answer</summary>

**A) Polymorphic or new malware** — Signatures need prior knowledge.

</details>

### 160. `D4-160` · Obj 4.5 · Scenario

Unauthorized devices keep connecting to switch ports in a lobby. Quick switch-level control?

- **A)** SAML
- **B)** SPF records
- **C)** DKIM
- **D)** Port security limiting MAC addresses / disabling unused ports

<details><summary>Answer</summary>

**D) Port security limiting MAC addresses / disabling unused ports** — Port security restricts devices per port.

</details>

### 161. `D4-161` · Obj 4.6 · Scenario

A user can create purchase orders but not approve them. This principle is:

- **A)** Job rotation
- **B)** Separation of duties
- **C)** Federation
- **D)** Least privilege only

<details><summary>Answer</summary>

**B) Separation of duties** — Splitting critical tasks prevents fraud.

</details>

### 162. `D4-162` · Obj 4.8 · Scenario

During containment, the team must decide whether to power off an infected server. Concern?

- **A)** Breaking the CRL
- **B)** Losing the backup
- **C)** Violating SPF
- **D)** Losing volatile evidence in RAM

<details><summary>Answer</summary>

**D) Losing volatile evidence in RAM** — Capture memory before shutting down.

</details>

### 163. `D4-163` · Obj 4.4 · Scenario

Logs from different systems show inconsistent timestamps, making correlation difficult. Fix?

- **A)** Increase log size
- **B)** Disable logging on some systems
- **C)** Synchronize clocks with NTP
- **D)** Use TFTP

<details><summary>Answer</summary>

**C) Synchronize clocks with NTP** — Accurate timestamps are essential.

</details>

### 164. `D4-164` · Obj 4.3 · Scenario

A new web server isn't in the scanner's target list and is never assessed. What process failed?

- **A)** CVSS scoring
- **B)** Asset inventory feeding vulnerability management
- **C)** Rescanning
- **D)** Responsible disclosure

<details><summary>Answer</summary>

**B) Asset inventory feeding vulnerability management** — You can't scan what you don't know exists.

</details>

### 165. `D4-165` · Obj 4.6 · MCQ

Kerberos authentication relies on:

- **A)** Community strings
- **B)** Tickets issued by a KDC and synchronized time
- **C)** SMS codes
- **D)** Plaintext passwords over the network

<details><summary>Answer</summary>

**B) Tickets issued by a KDC and synchronized time** — Clock skew breaks Kerberos.

</details>

### 166. `D4-166` · Obj 4.6 · MCQ

RADIUS vs TACACS+: TACACS+ is preferred for device administration because it:

- **A)** Encrypts the entire payload and separates AAA functions
- **B)** Is a Microsoft protocol
- **C)** Uses UDP
- **D)** Only encrypts the password

<details><summary>Answer</summary>

**A) Encrypts the entire payload and separates AAA functions** — TACACS+ (TCP 49) is granular for admin commands.

</details>
