# Scenario-Based Questions (all domains)

341 scenario questions pulled from every domain bank.

### 1. `D1-003` · Obj 1.1 · Scenario

A legacy SCADA server cannot be patched, so the team places it on an isolated VLAN with strict ACLs. What type of control is the VLAN isolation?

- **A)** Corrective
- **B)** Directive
- **C)** Deterrent
- **D)** Compensating

<details><summary>Answer</summary>

**D) Compensating** — It substitutes for the primary control (patching) that cannot be applied.

</details>

### 2. `D1-004` · Obj 1.1 · Scenario

After ransomware, the admin restores the file server from last night's backup. Which control type is the restore?

- **A)** Deterrent
- **B)** Preventive
- **C)** Detective
- **D)** Corrective

<details><summary>Answer</summary>

**D) Corrective** — Corrective controls fix or reduce damage after an incident.

</details>

### 3. `D1-008` · Obj 1.1 · Scenario

An IDS raises an alert when it sees a known exploit signature but does not block it. What control type is this?

- **A)** Preventive
- **B)** Compensating
- **C)** Corrective
- **D)** Detective

<details><summary>Answer</summary>

**D) Detective** — IDS identifies and alerts; IPS would be preventive.

</details>

### 4. `D1-010` · Obj 1.1 · Scenario

Auditors find that two-person approval cannot be implemented on a small team, so management adds a weekly log review of all wire transfers by an outside accountant. This is a:

- **A)** Directive control
- **B)** Compensating control
- **C)** Preventive control
- **D)** Deterrent control

<details><summary>Answer</summary>

**B) Compensating control** — An alternative control addressing the same risk when the primary is infeasible.

</details>

### 5. `D1-013` · Obj 1.2 · Scenario

A firm compares its current controls against NIST CSF to find what is missing before an audit. This activity is a:

- **A)** Tabletop exercise
- **B)** Gap analysis
- **C)** Penetration test
- **D)** Business impact analysis

<details><summary>Answer</summary>

**B) Gap analysis** — Gap analysis measures current state against a target framework.

</details>

### 6. `D1-016` · Obj 1.2 · Scenario

An attacker follows an employee through a secure door before it closes. Which physical control best prevents this?

- **A)** Bollards
- **B)** Badge reader alone
- **C)** Access control vestibule
- **D)** Security lighting

<details><summary>Answer</summary>

**C) Access control vestibule** — A vestibule (mantrap) allows only one person through at a time.

</details>

### 7. `D1-017` · Obj 1.2 · Scenario

The SOC places a file named Payroll_2026_FINAL.xlsx on a share; any access triggers an alert. This is a:

- **A)** Honeytoken
- **B)** Honeyfile
- **C)** Honeynet
- **D)** Honeypot

<details><summary>Answer</summary>

**B) Honeyfile** — A decoy document that alerts on access is a honeyfile.

</details>

### 8. `D1-018` · Obj 1.2 · Scenario

Developers embed a fake AWS access key in a private repo; if it is ever used, an alert fires. This is a:

- **A)** Honeyfile
- **B)** Sinkhole
- **C)** Honeypot
- **D)** Honeytoken

<details><summary>Answer</summary>

**D) Honeytoken** — A fake credential or data element is a honeytoken.

</details>

### 9. `D1-020` · Obj 1.2 · Scenario

Researchers deploy a single fake SSH server on the internet to capture attacker commands. This is a:

- **A)** Jump server
- **B)** Honeytoken
- **C)** Honeypot
- **D)** Honeynet

<details><summary>Answer</summary>

**C) Honeypot** — One decoy system is a honeypot.

</details>

### 10. `D1-024` · Obj 1.2 · Scenario

A motion-activated camera sensor that relies on detecting body heat is using which sensor type?

- **A)** Ultrasonic
- **B)** Microwave
- **C)** Infrared
- **D)** Pressure

<details><summary>Answer</summary>

**C) Infrared** — Infrared detects heat signatures.

</details>

### 11. `D1-025` · Obj 1.3 · Scenario

A firewall change caused an outage and the team had no documented way to return to the previous config. What was missing?

- **A)** Stakeholder list
- **B)** Impact analysis
- **C)** Backout plan
- **D)** Maintenance window

<details><summary>Answer</summary>

**C) Backout plan** — A backout (rollback) plan defines how to reverse a failed change.

</details>

### 12. `D1-027` · Obj 1.3 · Scenario

Before applying a database patch, the admin documents which applications depend on the DB and could be affected. This is part of:

- **A)** Allow listing
- **B)** Backout planning
- **C)** Version control
- **D)** Impact analysis

<details><summary>Answer</summary>

**D) Impact analysis** — Impact analysis evaluates effects of the change.

</details>

### 13. `D1-029` · Obj 1.3 · Scenario

After a change is completed, network diagrams and runbooks are not updated, leading to confusion in a later incident. Which change management element was skipped?

- **A)** Approval
- **B)** Test results
- **C)** Ownership
- **D)** Documentation updates

<details><summary>Answer</summary>

**D) Documentation updates** — Documentation must be updated after changes.

</details>

### 14. `D1-031` · Obj 1.3 · Scenario

A change requires restarting a legacy service that has not been restarted in years. What should be considered most?

- **A)** Risk transference
- **B)** Data sovereignty
- **C)** Key escrow
- **D)** Dependencies and potential downtime

<details><summary>Answer</summary>

**D) Dependencies and potential downtime** — Technical implications include restarts, downtime and legacy dependencies.

</details>

### 15. `D1-035` · Obj 1.4 · Scenario

Users report certificate revocation checks slow page loads and the privacy team dislikes clients contacting the CA. Best fix?

- **A)** Self-signed certificates
- **B)** Larger CRL
- **C)** Wildcard certificate
- **D)** OCSP stapling

<details><summary>Answer</summary>

**D) OCSP stapling** — The server attaches a signed OCSP response, removing client-to-CA queries.

</details>

### 16. `D1-038` · Obj 1.4 · Scenario

A company needs one certificate for www, mail and api subdomains of example.com. Cheapest single option?

- **A)** Code-signing certificate
- **B)** Wildcard certificate
- **C)** Separate EV certificates
- **D)** Self-signed root

<details><summary>Answer</summary>

**B) Wildcard certificate** — *.example.com covers one level of subdomains (a SAN cert would also work).

</details>

### 17. `D1-040` · Obj 1.4 · Scenario

A bank needs a dedicated, tamper-resistant appliance to generate and store thousands of keys for its payment systems. Best choice?

- **A)** Password vault
- **B)** TPM
- **C)** HSM
- **D)** USB token

<details><summary>Answer</summary>

**C) HSM** — HSMs are enterprise key-management appliances.

</details>

### 18. `D1-043` · Obj 1.4 · Scenario

A merchant replaces stored card numbers with random values mapped in a secure vault to reduce PCI scope. This is:

- **A)** Tokenization
- **B)** Hashing
- **C)** Steganography
- **D)** Masking

<details><summary>Answer</summary>

**A) Tokenization** — Tokenization substitutes data with a token; the vault maps it back.

</details>

### 19. `D1-044` · Obj 1.4 · Scenario

A help desk screen shows only the last four digits of a customer's card number. This is:

- **A)** Encryption
- **B)** Tokenization
- **C)** Obfuscation via steganography
- **D)** Data masking

<details><summary>Answer</summary>

**D) Data masking** — Masking hides part of the data on display.

</details>

### 20. `D1-047` · Obj 1.4 · Scenario

An attacker steals a web server's private key and cannot decrypt previously recorded TLS sessions. What property made this so?

- **A)** Key escrow
- **B)** Perfect forward secrecy
- **C)** OCSP stapling
- **D)** Certificate pinning

<details><summary>Answer</summary>

**B) Perfect forward secrecy** — Ephemeral keys (ECDHE) protect past sessions.

</details>

### 21. `D1-051` · Obj 1.4 · Scenario

A DBA must encrypt only the SSN column in a customer table. Best scope?

- **A)** Transport encryption
- **B)** Volume encryption
- **C)** Full-disk encryption
- **D)** Field/record-level encryption

<details><summary>Answer</summary>

**D) Field/record-level encryption** — Granular encryption protects specific fields even from DB users.

</details>

### 22. `D1-054` · Obj 1.4 · Scenario

Internal test servers use certificates the company generated itself, and browsers show warnings. These certificates are:

- **A)** Extended validation
- **B)** Self-signed
- **C)** Wildcard
- **D)** Revoked

<details><summary>Answer</summary>

**B) Self-signed** — Self-signed certs aren't trusted by public browsers by default.

</details>

### 23. `D1-058` · Obj 1.4 · Scenario

A mobile platform isolates biometric data in a separate processor area inaccessible to the main OS. This is a:

- **A)** HSM
- **B)** Key escrow
- **C)** Secure enclave
- **D)** TPM attestation server

<details><summary>Answer</summary>

**C) Secure enclave** — Secure enclaves isolate sensitive processing.

</details>

### 24. `D1-060` · Obj 1.2 · Scenario

A visitor badge, sign-in log, and escort requirement are used at a data center. Which goal do these mainly serve?

- **A)** Network segmentation
- **B)** Controlling and recording physical access
- **C)** Ensuring data integrity
- **D)** Providing non-repudiation of email

<details><summary>Answer</summary>

**B) Controlling and recording physical access** — They are physical access controls with accountability.

</details>

### 25. `D2-002` · Obj 2.1 · Scenario

A group defaces a pharmaceutical company's website with messages protesting drug prices. Most likely actor?

- **A)** Organized crime
- **B)** Nation-state
- **C)** Hacktivist
- **D)** Insider threat

<details><summary>Answer</summary>

**C) Hacktivist** — Ideological motivation and defacement point to hacktivists.

</details>

### 26. `D2-003` · Obj 2.1 · Scenario

A teenager uses a downloaded DDoS tool against a game server for bragging rights. This actor is:

- **A)** Organized crime
- **B)** Unskilled attacker
- **C)** Nation-state
- **D)** Competitor

<details><summary>Answer</summary>

**B) Unskilled attacker** — Low skill, borrowed tools, notoriety motive.

</details>

### 27. `D2-004` · Obj 2.1 · Scenario

Ransomware operators demand cryptocurrency and run a help desk for victims. Most likely actor?

- **A)** Organized crime
- **B)** Hacktivist
- **C)** Script kiddie
- **D)** Insider

<details><summary>Answer</summary>

**A) Organized crime** — Profit-driven, professional operations.

</details>

### 28. `D2-005` · Obj 2.1 · Scenario

Marketing staff start using an unapproved file-sharing SaaS to send large files to clients. This is:

- **A)** Shadow IT
- **B)** Insider threat with malicious intent
- **C)** Hacktivism
- **D)** Supply chain attack

<details><summary>Answer</summary>

**A) Shadow IT** — Unapproved IT use by well-meaning staff.

</details>

### 29. `D2-006` · Obj 2.1 · Scenario

A recently fired admin uses a backdoor account to delete backups. Most likely motivation?

- **A)** Philosophical
- **B)** War
- **C)** Revenge
- **D)** Espionage

<details><summary>Answer</summary>

**C) Revenge** — A disgruntled insider seeking revenge.

</details>

### 30. `D2-008` · Obj 2.1 · Scenario

Over 18 months, attackers quietly exfiltrate defense design documents with custom malware. Primary motivation?

- **A)** Financial gain
- **B)** Notoriety
- **C)** Revenge
- **D)** Espionage

<details><summary>Answer</summary>

**D) Espionage** — Long-term stealthy data theft = espionage.

</details>

### 31. `D2-010` · Obj 2.1 · Scenario

An actor floods a power utility's control network to cause blackouts during a geopolitical conflict. Motivation?

- **A)** Blackmail
- **B)** Ethical disclosure
- **C)** Notoriety
- **D)** War/service disruption

<details><summary>Answer</summary>

**D) War/service disruption** — State-level disruption tied to conflict.

</details>

### 32. `D2-011` · Obj 2.2 · Scenario

Employees receive SMS messages claiming a parcel is held and linking to a fake site. This is:

- **A)** Smishing
- **B)** Whaling
- **C)** Pharming
- **D)** Vishing

<details><summary>Answer</summary>

**A) Smishing** — Phishing via SMS is smishing.

</details>

### 33. `D2-012` · Obj 2.2 · Scenario

A caller claiming to be from the bank's fraud team asks a user to read back a one-time code. Channel used?

- **A)** Spear phishing
- **B)** Vishing
- **C)** Watering hole
- **D)** Smishing

<details><summary>Answer</summary>

**B) Vishing** — Voice-based social engineering is vishing.

</details>

### 34. `D2-013` · Obj 2.2 · Scenario

An attacker calls the help desk claiming to be a traveling VP locked out before a board meeting, inventing urgent context to get a reset. The core technique is:

- **A)** Tailgating
- **B)** Typosquatting
- **C)** Pretexting
- **D)** Vishing

<details><summary>Answer</summary>

**C) Pretexting** — The invented backstory is pretexting; phone is just the channel.

</details>

### 35. `D2-014` · Obj 2.2 · Scenario

The CFO receives a tailored email appearing to come from the CEO asking for an urgent wire transfer. Best description?

- **A)** Watering hole
- **B)** Smishing
- **C)** Typosquatting
- **D)** Business email compromise

<details><summary>Answer</summary>

**D) Business email compromise** — BEC targets payments by impersonating executives.

</details>

### 36. `D2-016` · Obj 2.2 · Scenario

Attackers compromise a local industry association website that engineers at the target firm visit regularly. This is a:

- **A)** Pharming attack
- **B)** Typosquatting attack
- **C)** Watering hole attack
- **D)** Brand impersonation

<details><summary>Answer</summary>

**C) Watering hole attack** — Infecting a site the target group frequents.

</details>

### 37. `D2-017` · Obj 2.2 · Scenario

A user mistypes the bank URL and lands on a lookalike site harvesting credentials. This is:

- **A)** DNS sinkholing
- **B)** Pharming
- **C)** Watering hole
- **D)** Typosquatting

<details><summary>Answer</summary>

**D) Typosquatting** — Registering misspelled domains is typosquatting.

</details>

### 38. `D2-018` · Obj 2.2 · Scenario

USB drives labeled "Salary Review" are left in the company parking lot. What vector is being used?

- **A)** Supply chain
- **B)** Unsecure network
- **C)** Removable device
- **D)** Message-based

<details><summary>Answer</summary>

**C) Removable device** — Dropped USB baiting uses removable media.

</details>

### 39. `D2-019` · Obj 2.2 · Scenario

A vendor's software update mechanism is compromised and pushes malware to all customers. This vector is:

- **A)** Default credentials
- **B)** Open service port
- **C)** Supply chain
- **D)** Watering hole

<details><summary>Answer</summary>

**C) Supply chain** — Compromise through a supplier is a supply chain attack.

</details>

### 40. `D2-020` · Obj 2.2 · Scenario

A new IP camera is installed with admin/admin still configured and is quickly compromised. Vector?

- **A)** Zero-day
- **B)** Supply chain
- **C)** Bluetooth
- **D)** Default credentials

<details><summary>Answer</summary>

**D) Default credentials** — Unchanged defaults are a common vector.

</details>

### 41. `D2-022` · Obj 2.2 · Scenario

An unsupported Windows Server 2008 box remains in production. What vector does this represent?

- **A)** Message-based
- **B)** Supply chain
- **C)** Removable media
- **D)** Unsupported system

<details><summary>Answer</summary>

**D) Unsupported system** — EOL systems no longer get security patches.

</details>

### 42. `D2-024` · Obj 2.2 · Scenario

A malicious PDF exploits a reader vulnerability when opened. Vector type?

- **A)** Default credentials
- **B)** Voice-based
- **C)** Unsecure network
- **D)** File-based

<details><summary>Answer</summary>

**D) File-based** — Malicious files are a file-based vector.

</details>

### 43. `D2-026` · Obj 2.2 · Scenario

A fake website copies a bank's logo, colors and layout to trick customers. This is:

- **A)** Shadow IT
- **B)** Vishing
- **C)** Watering hole
- **D)** Brand impersonation

<details><summary>Answer</summary>

**D) Brand impersonation** — Imitating a brand to deceive users.

</details>

### 44. `D2-027` · Obj 2.2 · Scenario

An attacker in a café sets up a Wi-Fi network with the same SSID as the café. Vector category?

- **A)** Supply chain
- **B)** Default credentials
- **C)** File-based
- **D)** Unsecure network (wireless)

<details><summary>Answer</summary>

**D) Unsecure network (wireless)** — Evil twin attacks exploit wireless networks.

</details>

### 45. `D2-028` · Obj 2.3 · Scenario

An application copies user input into a fixed-size stack buffer without bounds checks, letting attackers overwrite the return address. Vulnerability?

- **A)** Race condition
- **B)** Integer overflow
- **C)** Stack-based buffer overflow
- **D)** SQL injection

<details><summary>Answer</summary>

**C) Stack-based buffer overflow** — Excess data overwrites adjacent stack memory, including the return pointer.

</details>

### 46. `D2-029` · Obj 2.3 · Scenario

A banking app checks a balance, then a second request withdraws before the first completes, allowing double spending. Vulnerability?

- **A)** Directory traversal
- **B)** XSS
- **C)** Buffer overflow
- **D)** Race condition (TOC/TOU)

<details><summary>Answer</summary>

**D) Race condition (TOC/TOU)** — Time-of-check to time-of-use flaw.

</details>

### 47. `D2-030` · Obj 2.3 · Scenario

A login form accepts ' OR 1=1-- and logs the attacker in. Best remediation?

- **A)** Use HTTPS
- **B)** Increase password length
- **C)** Parameterized queries
- **D)** Enable CAPTCHA

<details><summary>Answer</summary>

**C) Parameterized queries** — Prepared statements separate code from data.

</details>

### 48. `D2-031` · Obj 2.3 · Scenario

A forum post containing a script executes in every visitor's browser who views the thread. This is:

- **A)** SQL injection
- **B)** CSRF
- **C)** Reflected XSS
- **D)** Stored XSS

<details><summary>Answer</summary>

**D) Stored XSS** — The payload is saved on the server and served to all visitors.

</details>

### 49. `D2-032` · Obj 2.3 · Scenario

A malicious link includes a script in a URL parameter that the site echoes back in the error page. This is:

- **A)** Stored XSS
- **B)** Reflected XSS
- **C)** SSRF
- **D)** Buffer overflow

<details><summary>Answer</summary>

**B) Reflected XSS** — The payload is reflected from the request, not stored.

</details>

### 50. `D2-035` · Obj 2.3 · Scenario

An employee installs apps from an unofficial store on a corporate phone. This is:

- **A)** Rooting
- **B)** Bluejacking
- **C)** Side loading
- **D)** Jailbreaking

<details><summary>Answer</summary>

**C) Side loading** — Installing outside the official store is side loading.

</details>

### 51. `D2-037` · Obj 2.3 · Scenario

A cloud storage bucket holding customer records is set to public read. Vulnerability type?

- **A)** Zero-day
- **B)** Buffer overflow
- **C)** Race condition
- **D)** Misconfiguration

<details><summary>Answer</summary>

**D) Misconfiguration** — Insecure settings are misconfigurations.

</details>

### 52. `D2-038` · Obj 2.3 · Scenario

Routers whose vendor stopped releasing firmware updates two years ago are still in use. Vulnerability type?

- **A)** Memory injection
- **B)** End-of-life hardware
- **C)** Zero-day
- **D)** Shadow IT

<details><summary>Answer</summary>

**B) End-of-life hardware** — EOL devices accumulate unpatched flaws.

</details>

### 53. `D2-040` · Obj 2.3 · Scenario

A popular open-source library used by the company's app is found to contain a backdoor. Vulnerability category?

- **A)** Side loading
- **B)** Software supply chain
- **C)** Firmware
- **D)** Misconfiguration

<details><summary>Answer</summary>

**B) Software supply chain** — Third-party code introduced the risk.

</details>

### 54. `D2-041` · Obj 2.3 · Scenario

A calculation adds two large values and the result wraps to a negative number, bypassing a size check. This is:

- **A)** Race condition
- **B)** Integer overflow
- **C)** Directory traversal
- **D)** Stack overflow

<details><summary>Answer</summary>

**B) Integer overflow** — Arithmetic exceeding the type's maximum wraps around.

</details>

### 55. `D2-044` · Obj 2.3 · Scenario

Memory from a deleted VM is reassigned to another tenant who can read remnants. This is:

- **A)** Tokenization
- **B)** Resource reuse
- **C)** Sandboxing
- **D)** VM escape

<details><summary>Answer</summary>

**B) Resource reuse** — Insufficient clearing of reused resources.

</details>

### 56. `D2-045` · Obj 2.4 · Scenario

Users' files are renamed with a .locked extension and a text file demands Bitcoin. Malware type?

- **A)** Rootkit
- **B)** Ransomware
- **C)** Spyware
- **D)** Logic bomb

<details><summary>Answer</summary>

**B) Ransomware** — Encryption plus ransom note.

</details>

### 57. `D2-046` · Obj 2.4 · Scenario

Malware spreads from host to host across the network via an SMB flaw with no user interaction. Type?

- **A)** Trojan
- **B)** Virus
- **C)** Logic bomb
- **D)** Worm

<details><summary>Answer</summary>

**D) Worm** — Self-propagation without user action = worm.

</details>

### 58. `D2-047` · Obj 2.4 · Scenario

A free "PDF converter" works as advertised but also opens a backdoor that gives the attacker remote control. Best classification?

- **A)** Bloatware
- **B)** Worm
- **C)** Logic bomb
- **D)** Remote access Trojan

<details><summary>Answer</summary>

**D) Remote access Trojan** — Legitimate-looking program with remote control = RAT.

</details>

### 59. `D2-048` · Obj 2.4 · Scenario

A developer plants code that deletes the payroll database if his account is ever disabled. This is a:

- **A)** Rootkit
- **B)** Keylogger
- **C)** Logic bomb
- **D)** Worm

<details><summary>Answer</summary>

**C) Logic bomb** — Triggered by a condition/event.

</details>

### 60. `D2-049` · Obj 2.4 · Scenario

Antivirus and Task Manager show nothing, but network traffic reveals beaconing; the malware modified the kernel to hide itself. Type?

- **A)** Virus
- **B)** Rootkit
- **C)** Bloatware
- **D)** Adware

<details><summary>Answer</summary>

**B) Rootkit** — Rootkits hide at kernel or boot level.

</details>

### 61. `D2-050` · Obj 2.4 · Scenario

No malicious files are found on disk; the attack runs via PowerShell in memory and WMI persistence. This is:

- **A)** Ransomware
- **B)** Boot sector virus
- **C)** Fileless malware
- **D)** Bloatware

<details><summary>Answer</summary>

**C) Fileless malware** — Fileless malware lives in memory and legitimate tools.

</details>

### 62. `D2-052` · Obj 2.4 · Scenario

Logs show one password tried against 2,000 accounts, once each, avoiding lockouts. Attack?

- **A)** Credential stuffing of one account
- **B)** Rainbow table
- **C)** Brute force
- **D)** Password spraying

<details><summary>Answer</summary>

**D) Password spraying** — One common password across many accounts.

</details>

### 63. `D2-053` · Obj 2.4 · Scenario

A user authenticates from Toronto, then from Singapore 12 minutes later. Indicator?

- **A)** Impossible travel
- **B)** Missing logs
- **C)** Resource consumption
- **D)** Account lockout

<details><summary>Answer</summary>

**A) Impossible travel** — Physically impossible locations in the time window.

</details>

### 64. `D2-054` · Obj 2.4 · Scenario

An attacker captures an authentication token and resends it later to gain access. Attack?

- **A)** Collision attack
- **B)** Replay attack
- **C)** Downgrade attack
- **D)** Birthday attack

<details><summary>Answer</summary>

**B) Replay attack** — Reusing captured valid credentials or tokens.

</details>

### 65. `D2-055` · Obj 2.4 · Scenario

A victim logged into their bank clicks a link that silently submits a transfer request using their session. Attack?

- **A)** SSRF
- **B)** CSRF
- **C)** Stored XSS
- **D)** SQL injection

<details><summary>Answer</summary>

**B) CSRF** — Cross-site request forgery abuses the victim's authenticated session.

</details>

### 66. `D2-056` · Obj 2.4 · Scenario

An attacker makes a web app fetch http://169.254.169.254 to read cloud metadata credentials. Attack?

- **A)** Clickjacking
- **B)** SSRF
- **C)** CSRF
- **D)** Directory traversal

<details><summary>Answer</summary>

**B) SSRF** — Server-side request forgery makes the server issue requests.

</details>

### 67. `D2-057` · Obj 2.4 · Scenario

A web request contains ../../../../etc/passwd in a filename parameter. Attack?

- **A)** Buffer overflow
- **B)** XSS
- **C)** Directory traversal
- **D)** SQL injection

<details><summary>Answer</summary>

**C) Directory traversal** — Path traversal reaches files outside the web root.

</details>

### 68. `D2-058` · Obj 2.4 · Scenario

An attacker forces a client and server to negotiate an older, weaker TLS version. Attack?

- **A)** Birthday
- **B)** Downgrade
- **C)** Replay
- **D)** Pass-the-hash

<details><summary>Answer</summary>

**B) Downgrade** — Downgrade attacks remove stronger protections.

</details>

### 69. `D2-060` · Obj 2.4 · Scenario

Users connect to "CorpWiFi" but it's an attacker AP broadcasting the same SSID with a stronger signal. Attack?

- **A)** War driving
- **B)** Deauthentication only
- **C)** Evil twin
- **D)** Bluesnarfing

<details><summary>Answer</summary>

**C) Evil twin** — A rogue AP impersonating a legit SSID.

</details>

### 70. `D2-061` · Obj 2.4 · Scenario

An unauthorized wireless AP is found plugged into a conference room network jack by an employee. This is a:

- **A)** Jump box
- **B)** Evil twin
- **C)** Rogue access point
- **D)** Honeypot

<details><summary>Answer</summary>

**C) Rogue access point** — Unauthorized AP on the network.

</details>

### 71. `D2-062` · Obj 2.4 · Scenario

Users are repeatedly kicked off Wi-Fi and then reconnect to a malicious network. Which attack likely precedes this?

- **A)** Smurf
- **B)** DNS poisoning
- **C)** Replay
- **D)** Deauthentication attack

<details><summary>Answer</summary>

**D) Deauthentication attack** — Deauth frames force clients to reconnect.

</details>

### 72. `D2-063` · Obj 2.4 · Scenario

A DNS server's cache returns the attacker's IP for the company's banking domain. Attack?

- **A)** Domain hijacking via registrar
- **B)** Typosquatting
- **C)** ARP spoofing
- **D)** DNS cache poisoning

<details><summary>Answer</summary>

**D) DNS cache poisoning** — Corrupted DNS cache records redirect users.

</details>

### 73. `D2-064` · Obj 2.4 · Scenario

An attacker on the LAN intercepts and modifies traffic between a user and the gateway. Attack class?

- **A)** DDoS
- **B)** On-path (MITM)
- **C)** Replay
- **D)** Collision

<details><summary>Answer</summary>

**B) On-path (MITM)** — An on-path attacker sits between two parties.

</details>

### 74. `D2-065` · Obj 2.4 · Scenario

Small DNS queries with a spoofed victim IP generate large responses flooding the victim. Attack?

- **A)** Replay
- **B)** Amplified/reflected DDoS
- **C)** Evil twin
- **D)** SYN flood from one host

<details><summary>Answer</summary>

**B) Amplified/reflected DDoS** — Amplification uses reflectors to magnify traffic.

</details>

### 75. `D2-066` · Obj 2.4 · Scenario

A badge is copied by an attacker holding a reader near an employee's pocket. Attack?

- **A)** Shoulder surfing
- **B)** Tailgating
- **C)** RFID cloning
- **D)** Skimming of magstripes at POS

<details><summary>Answer</summary>

**C) RFID cloning** — Cloning contactless credentials.

</details>

### 76. `D2-067` · Obj 2.4 · Scenario

A user's account is locked out every morning though they never mistype their password. Most likely indicator of?

- **A)** Brute-force attempts against the account
- **B)** Data exfiltration
- **C)** Impossible travel
- **D)** Bloatware

<details><summary>Answer</summary>

**A) Brute-force attempts against the account** — Repeated failed attempts trigger lockouts.

</details>

### 77. `D2-068` · Obj 2.4 · Scenario

Security logs for a server have a six-hour gap during the night of a suspected compromise. Indicator?

- **A)** Blocked content
- **B)** Resource inaccessibility
- **C)** Concurrent session usage
- **D)** Missing logs

<details><summary>Answer</summary>

**D) Missing logs** — Attackers often clear or stop logging.

</details>

### 78. `D2-069` · Obj 2.4 · Scenario

A user's session appears active simultaneously from two different workstations. Indicator?

- **A)** Impossible travel only
- **B)** Account lockout
- **C)** Concurrent session usage
- **D)** Out-of-cycle logging

<details><summary>Answer</summary>

**C) Concurrent session usage** — Same account in use at the same time from multiple places.

</details>

### 79. `D2-070` · Obj 2.4 · Scenario

The company's customer database appears for sale on a dark web forum. Indicator type?

- **A)** Blocked content
- **B)** Published/documented
- **C)** Resource consumption
- **D)** Out-of-cycle logging

<details><summary>Answer</summary>

**B) Published/documented** — Public evidence of compromise.

</details>

### 80. `D2-071` · Obj 2.4 · Scenario

A server's CPU sits at 100% and outbound traffic spikes at night; a cryptominer is found. Indicator?

- **A)** Resource consumption
- **B)** Missing logs
- **C)** Account lockout
- **D)** Impossible travel

<details><summary>Answer</summary>

**A) Resource consumption** — Unexplained resource usage.

</details>

### 81. `D2-072` · Obj 2.4 · Scenario

An attacker uses a captured NTLM hash to authenticate without cracking it. Attack?

- **A)** Password spraying
- **B)** Rainbow table
- **C)** Dictionary
- **D)** Pass-the-hash

<details><summary>Answer</summary>

**D) Pass-the-hash** — The hash itself is reused as the credential.

</details>

### 82. `D2-073` · Obj 2.4 · Scenario

Keystrokes, including passwords, are sent to a remote server from an infected workstation. Malware?

- **A)** Logic bomb
- **B)** Bloatware
- **C)** Worm
- **D)** Keylogger

<details><summary>Answer</summary>

**D) Keylogger** — Records keystrokes.

</details>

### 83. `D2-075` · Obj 2.4 · Scenario

Password hashes are cracked using a precomputed table of hashes. Attack?

- **A)** Rainbow table
- **B)** Replay
- **C)** Pass-the-ticket
- **D)** Password spraying

<details><summary>Answer</summary>

**A) Rainbow table** — Precomputed hash lookups; salts defeat them.

</details>

### 84. `D2-076` · Obj 2.4 · Scenario

An app grants a standard user admin rights after exploiting a flaw in a service running as SYSTEM. Attack?

- **A)** Directory traversal
- **B)** Privilege escalation
- **C)** CSRF
- **D)** Replay

<details><summary>Answer</summary>

**B) Privilege escalation** — Gaining higher privileges than assigned.

</details>

### 85. `D2-077` · Obj 2.4 · Scenario

A spike of logins at 3 AM, outside the user's normal pattern, is flagged by UEBA. What indicator type is this?

- **A)** Out-of-cycle/anomalous activity
- **B)** Published/documented
- **C)** Missing logs
- **D)** Blocked content

<details><summary>Answer</summary>

**A) Out-of-cycle/anomalous activity** — Behavior outside the baseline.

</details>

### 86. `D2-078` · Obj 2.4 · Scenario

An attacker uses lists of username/password pairs leaked from another site against the company's VPN. Attack?

- **A)** Brute force on one account
- **B)** Rainbow table
- **C)** Password spraying
- **D)** Credential stuffing

<details><summary>Answer</summary>

**D) Credential stuffing** — Reusing leaked credentials across services.

</details>

### 87. `D2-080` · Obj 2.4 · Scenario

A web page overlays an invisible button so a user clicking "Play" actually clicks "Delete account". Attack?

- **A)** Typosquatting
- **B)** Stored XSS
- **C)** CSRF
- **D)** Clickjacking

<details><summary>Answer</summary>

**D) Clickjacking** — UI redress tricks users into clicks.

</details>

### 88. `D2-081` · Obj 2.4 · Scenario

Attackers send a wave of SYN packets without completing handshakes, exhausting server connections. Attack?

- **A)** Replay
- **B)** Smurf amplification only
- **C)** ARP poisoning
- **D)** SYN flood (DoS)

<details><summary>Answer</summary>

**D) SYN flood (DoS)** — Half-open connections exhaust resources.

</details>

### 89. `D2-082` · Obj 2.4 · Scenario

ARP replies falsely map the gateway's IP to the attacker's MAC. Attack?

- **A)** ARP poisoning
- **B)** MAC flooding
- **C)** VLAN hopping
- **D)** DNS poisoning

<details><summary>Answer</summary>

**A) ARP poisoning** — Enables on-path interception on a LAN.

</details>

### 90. `D2-083` · Obj 2.4 · Scenario

A switch is flooded with fake MAC addresses until it starts broadcasting all frames. Attack?

- **A)** VLAN hopping
- **B)** ARP poisoning
- **C)** MAC flooding
- **D)** Evil twin

<details><summary>Answer</summary>

**C) MAC flooding** — CAM table overflow turns the switch into a hub.

</details>

### 91. `D2-084` · Obj 2.4 · Scenario

Users in a branch cannot reach the intranet, but the server is up; DNS logs show NXDOMAIN injection. Indicator category?

- **A)** Impossible travel
- **B)** Concurrent sessions
- **C)** Published/documented
- **D)** Resource inaccessibility

<details><summary>Answer</summary>

**D) Resource inaccessibility** — Services become unreachable.

</details>

### 92. `D2-085` · Obj 2.5 · Scenario

The best way to stop users from running unauthorized executables on kiosks is:

- **A)** Stronger passwords
- **B)** Antivirus signatures only
- **C)** Web filtering
- **D)** Application allow list

<details><summary>Answer</summary>

**D) Application allow list** — Only approved apps can run.

</details>

### 93. `D2-087` · Obj 2.5 · Scenario

After a server is retired, its data is wiped and it is removed from DNS and the asset inventory. This is:

- **A)** Hardening
- **B)** Patching
- **C)** Decommissioning
- **D)** Isolation

<details><summary>Answer</summary>

**C) Decommissioning** — Proper retirement of assets.

</details>

### 94. `D2-088` · Obj 2.5 · Scenario

A workstation shows signs of compromise; the analyst disconnects it from the network while keeping it powered on. This mitigation is:

- **A)** Patching
- **B)** Decommissioning
- **C)** Allow listing
- **D)** Isolation

<details><summary>Answer</summary>

**D) Isolation** — Isolation contains the threat while preserving evidence.

</details>

### 95. `D2-090` · Obj 2.5 · Scenario

A hardening checklist for new servers would include all EXCEPT:

- **A)** Installing host-based firewall
- **B)** Changing default passwords
- **C)** Enabling all default services for compatibility
- **D)** Disabling unused ports

<details><summary>Answer</summary>

**C) Enabling all default services for compatibility** — Hardening removes unnecessary services.

</details>

### 96. `D2-091` · Obj 2.5 · Scenario

To ensure servers stay at the approved configuration, the team uses automated tools that revert drift. This is:

- **A)** Decommissioning
- **B)** Configuration enforcement
- **C)** Segmentation
- **D)** Tokenization

<details><summary>Answer</summary>

**B) Configuration enforcement** — Enforcing baselines automatically.

</details>

### 97. `D2-093` · Obj 2.5 · Scenario

A critical vulnerability is announced for the VPN appliance. Most direct mitigation?

- **A)** Run a phishing simulation
- **B)** Buy cyber insurance
- **C)** Add a warning banner
- **D)** Apply the vendor patch

<details><summary>Answer</summary>

**D) Apply the vendor patch** — Patching removes the vulnerability.

</details>

### 98. `D2-094` · Obj 2.5 · Scenario

To protect against stolen laptops exposing data, the best mitigation is:

- **A)** Web filtering
- **B)** Port security
- **C)** Application allow list
- **D)** Full-disk encryption

<details><summary>Answer</summary>

**D) Full-disk encryption** — Encryption keeps data unreadable at rest.

</details>

### 99. `D2-096` · Obj 2.5 · Scenario

An ACL is applied so only HR can read the salary share. Which mitigation is this?

- **A)** Patching
- **B)** Segmentation
- **C)** Access control
- **D)** Encryption

<details><summary>Answer</summary>

**C) Access control** — ACLs/permissions restrict access.

</details>

### 100. `D2-097` · Obj 2.3 · Scenario

A web app uses user-supplied XML and the parser loads external entities, exposing local files. Vulnerability?

- **A)** Race condition
- **B)** Integer overflow
- **C)** Stored XSS
- **D)** XXE injection

<details><summary>Answer</summary>

**D) XXE injection** — XML External Entity injection.

</details>

### 101. `D2-098` · Obj 2.3 · Scenario

Firmware on a fleet of BIOS chips contains a flaw allowing persistence below the OS. Vulnerability category?

- **A)** Cloud-specific
- **B)** Firmware/hardware
- **C)** Web-based
- **D)** Social engineering

<details><summary>Answer</summary>

**B) Firmware/hardware** — Hardware/firmware vulnerabilities survive OS reinstalls.

</details>

### 102. `D2-100` · Obj 2.3 · Scenario

Android devices with unlocked bootloaders allow users to gain superuser access. This is:

- **A)** Bluesnarfing
- **B)** Jailbreaking
- **C)** Rooting
- **D)** Side loading

<details><summary>Answer</summary>

**C) Rooting** — Rooting is the Android equivalent of jailbreaking.

</details>

### 103. `D2-101` · Obj 2.2 · Scenario

Attackers exploit Bluetooth to pull contacts from phones without pairing. This is:

- **A)** Bluesnarfing
- **B)** Bluejacking
- **C)** Evil twin
- **D)** War driving

<details><summary>Answer</summary>

**A) Bluesnarfing** — Bluesnarfing steals data; bluejacking only sends messages.

</details>

### 104. `D2-102` · Obj 2.2 · Scenario

An attacker drives around scanning for open Wi-Fi networks. This is:

- **A)** Pharming
- **B)** Evil twin
- **C)** War dialing
- **D)** War driving

<details><summary>Answer</summary>

**D) War driving** — Mapping wireless networks while moving.

</details>

### 105. `D2-103` · Obj 2.2 · Scenario

Users are redirected to a fake site even when typing the correct URL because their hosts file was modified. Attack?

- **A)** Pharming
- **B)** Whaling
- **C)** Watering hole
- **D)** Typosquatting

<details><summary>Answer</summary>

**A) Pharming** — Pharming redirects through DNS/hosts manipulation.

</details>

### 106. `D2-105` · Obj 2.1 · Scenario

An actor releases stolen emails to expose what they view as corporate wrongdoing, without seeking money. Motivation?

- **A)** Blackmail
- **B)** Philosophical/ethical
- **C)** Financial gain
- **D)** War

<details><summary>Answer</summary>

**B) Philosophical/ethical** — Ideological disclosure.

</details>

### 107. `D2-106` · Obj 2.1 · Scenario

An attacker threatens to publish stolen patient photos unless paid. Motivation?

- **A)** Blackmail/extortion
- **B)** Notoriety
- **C)** Espionage
- **D)** Revenge

<details><summary>Answer</summary>

**A) Blackmail/extortion** — Extortion using stolen data.

</details>

### 108. `D2-107` · Obj 2.4 · Scenario

EDR shows Word spawning PowerShell that downloads an encoded payload. Most likely initial vector?

- **A)** DNS amplification
- **B)** RFID cloning
- **C)** Malicious macro document
- **D)** Rogue AP

<details><summary>Answer</summary>

**C) Malicious macro document** — Office spawning PowerShell is classic macro malware.

</details>

### 109. `D2-108` · Obj 2.4 · Scenario

A single host generates thousands of DNS queries with long random subdomains to an external domain. Most likely?

- **A)** DNS tunneling for exfiltration/C2
- **B)** DNS amplification against the host
- **C)** Dictionary attack
- **D)** Typosquatting

<details><summary>Answer</summary>

**A) DNS tunneling for exfiltration/C2** — Encoded data in DNS queries suggests tunneling.

</details>

### 110. `D2-109` · Obj 2.5 · Scenario

Medical devices that cannot run agents are placed on a separate network with restricted access. Mitigation?

- **A)** Segmentation/isolation
- **B)** Allow listing on the device
- **C)** Decommissioning
- **D)** Configuration enforcement via EDR

<details><summary>Answer</summary>

**A) Segmentation/isolation** — When hardening isn't possible, isolate.

</details>

### 111. `D2-110` · Obj 2.5 · Scenario

Which mitigation best reduces the impact of a compromised standard user account?

- **A)** Faster NTP sync
- **B)** Full-disk encryption
- **C)** Least privilege
- **D)** Warning banners

<details><summary>Answer</summary>

**C) Least privilege** — Limited permissions limit damage.

</details>

### 112. `D3-001` · Obj 3.1 · Scenario

A company uses a SaaS CRM and a breach occurs because a salesperson reused a weak password. Who is responsible for preventing this?

- **A)** The cloud hosting data center
- **B)** The SaaS provider
- **C)** The ISP
- **D)** The customer

<details><summary>Answer</summary>

**D) The customer** — In SaaS the customer still owns user access and data.

</details>

### 113. `D3-004` · Obj 3.1 · Scenario

Developers deploy infrastructure from version-controlled Terraform templates scanned for misconfigurations before deployment. This is:

- **A)** Infrastructure as code
- **B)** SD-WAN
- **C)** Microservices
- **D)** Serverless

<details><summary>Answer</summary>

**A) Infrastructure as code** — IaC makes infrastructure repeatable and testable.

</details>

### 114. `D3-008` · Obj 3.1 · Scenario

An ICS controlling water treatment must prioritize which CIA element?

- **A)** Non-repudiation
- **B)** Confidentiality
- **C)** Anonymity
- **D)** Availability

<details><summary>Answer</summary>

**D) Availability** — Industrial systems prioritize availability and safety.

</details>

### 115. `D3-009` · Obj 3.1 · Scenario

A factory's PLCs cannot be patched without vendor recertification. Best architectural protection?

- **A)** Install antivirus on the PLCs
- **B)** Isolate them on a segmented, air-gapped or tightly firewalled network
- **C)** Move them to a public cloud
- **D)** Expose them via VPN to all staff

<details><summary>Answer</summary>

**B) Isolate them on a segmented, air-gapped or tightly firewalled network** — Segmentation compensates for inability to patch.

</details>

### 116. `D3-012` · Obj 3.1 · Scenario

A smart thermostat vendor stopped issuing updates and the devices have hard-coded credentials. Main architecture concern?

- **A)** Federation
- **B)** Data sovereignty
- **C)** Key escrow
- **D)** IoT devices with inability to patch

<details><summary>Answer</summary>

**D) IoT devices with inability to patch** — IoT often lacks patching and secure defaults.

</details>

### 117. `D3-015` · Obj 3.1 · Scenario

A small company wants fast recovery and low maintenance without running its own data center. Which consideration favors cloud?

- **A)** Ease of recovery and reduced management overhead
- **B)** Air-gapping
- **C)** Total physical control
- **D)** Unlimited customization of hardware

<details><summary>Answer</summary>

**A) Ease of recovery and reduced management overhead** — Cloud trades control for convenience and resilience.

</details>

### 118. `D3-019` · Obj 3.2 · Scenario

Public web servers must be reachable from the internet while protecting the internal LAN. Where should they be placed?

- **A)** Air-gapped network
- **B)** Internal LAN
- **C)** Screened subnet (DMZ)
- **D)** Management VLAN

<details><summary>Answer</summary>

**C) Screened subnet (DMZ)** — DMZ isolates public-facing services.

</details>

### 119. `D3-020` · Obj 3.2 · Scenario

If a hospital's inline security appliance fails, patient-monitoring traffic must keep flowing. Configure it to:

- **A)** Fail closed
- **B)** Drop all traffic
- **C)** Fail secure
- **D)** Fail open

<details><summary>Answer</summary>

**D) Fail open** — Fail-open prioritizes availability.

</details>

### 120. `D3-021` · Obj 3.2 · Scenario

A bank wants its firewall to block all traffic if the device fails. Configuration?

- **A)** Fail open
- **B)** Tap mode
- **C)** Fail closed
- **D)** Passive mode

<details><summary>Answer</summary>

**C) Fail closed** — Fail-closed prioritizes security.

</details>

### 121. `D3-023` · Obj 3.2 · Scenario

Administrators must access servers in a secure zone only through a hardened, monitored intermediary host. This host is a:

- **A)** Load balancer
- **B)** Reverse proxy
- **C)** Honeypot
- **D)** Jump server

<details><summary>Answer</summary>

**D) Jump server** — Jump/bastion hosts concentrate admin access.

</details>

### 122. `D3-024` · Obj 3.2 · Scenario

A company wants to inspect and filter employees' outbound web traffic. Best device?

- **A)** Load balancer
- **B)** Forward proxy
- **C)** Reverse proxy
- **D)** WAF in front of the web server

<details><summary>Answer</summary>

**B) Forward proxy** — Forward proxies act for internal clients.

</details>

### 123. `D3-025` · Obj 3.2 · Scenario

A device in front of the web servers terminates TLS, hides server identities and caches content. Device?

- **A)** IDS
- **B)** Reverse proxy
- **C)** Jump server
- **D)** Forward proxy

<details><summary>Answer</summary>

**B) Reverse proxy** — Reverse proxies protect servers.

</details>

### 124. `D3-026` · Obj 3.2 · Scenario

The company needs to block SQL injection and XSS attacks against its public web app. Best device?

- **A)** Web application firewall
- **B)** NetFlow collector
- **C)** UTM at a branch office
- **D)** Layer 4 firewall

<details><summary>Answer</summary>

**A) Web application firewall** — WAFs inspect HTTP at layer 7.

</details>

### 125. `D3-028` · Obj 3.2 · Scenario

A 20-person office wants a single appliance providing firewall, IPS, antivirus, and content filtering. Best choice?

- **A)** WAF
- **B)** UTM
- **C)** HSM
- **D)** Jump server

<details><summary>Answer</summary>

**B) UTM** — Unified threat management bundles features.

</details>

### 126. `D3-030` · Obj 3.2 · Scenario

Employees plug unknown laptops into conference-room jacks. Which control authenticates devices before granting network access?

- **A)** 802.1X port-based NAC
- **B)** SNMP traps
- **C)** DNS filtering
- **D)** Port mirroring

<details><summary>Answer</summary>

**A) 802.1X port-based NAC** — 802.1X blocks unauthenticated ports.

</details>

### 127. `D3-033` · Obj 3.2 · Scenario

Two offices need a permanent encrypted connection across the internet. Best solution?

- **A)** Telnet tunnel
- **B)** Site-to-site IPsec VPN
- **C)** Remote-access SSL VPN per user
- **D)** WPA3 bridge

<details><summary>Answer</summary>

**B) Site-to-site IPsec VPN** — Site-to-site VPN links networks.

</details>

### 128. `D3-034` · Obj 3.2 · Scenario

A company with many branches wants cloud-delivered networking combined with SWG, CASB, ZTNA and FWaaS. This is:

- **A)** NAC
- **B)** SASE
- **C)** SD-WAN alone
- **D)** MPLS

<details><summary>Answer</summary>

**B) SASE** — Secure Access Service Edge converges networking and security.

</details>

### 129. `D3-036` · Obj 3.2 · Scenario

An IPS is deployed inline to automatically drop malicious packets. This is an example of:

- **A)** Active, inline device placement
- **B)** Fail-open honeynet
- **C)** Tap mode
- **D)** Passive monitoring

<details><summary>Answer</summary>

**A) Active, inline device placement** — Inline devices can block.

</details>

### 130. `D3-038` · Obj 3.2 · Scenario

When selecting a firewall, the team weighs licensing cost, PCI requirements and staff skills. Which factors are these?

- **A)** Data sovereignty
- **B)** Fail modes
- **C)** Cost, compliance, and ease of management
- **D)** Attack surface reduction only

<details><summary>Answer</summary>

**C) Cost, compliance, and ease of management** — Selection of effective controls considers these.

</details>

### 131. `D3-040` · Obj 3.2 · Scenario

Sensors are placed at the network edge and between internal zones to collect traffic for analysis. This illustrates:

- **A)** Fail-closed configuration
- **B)** Tokenization
- **C)** Device placement to gain visibility across zones
- **D)** Data masking

<details><summary>Answer</summary>

**C) Device placement to gain visibility across zones** — Placement determines what you can see.

</details>

### 132. `D3-042` · Obj 3.2 · Scenario

Remote employees need secure access to specific internal apps, verified per session based on identity and device posture, without full network access. Best solution?

- **A)** Traditional full-tunnel VPN
- **B)** ZTNA
- **C)** Port forwarding
- **D)** Open RDP

<details><summary>Answer</summary>

**B) ZTNA** — Zero trust network access grants per-app access.

</details>

### 133. `D3-045` · Obj 3.3 · Scenario

A laptop with customer data is stolen. Which protects data at rest?

- **A)** DNSSEC
- **B)** TLS
- **C)** IPsec
- **D)** Full-disk encryption

<details><summary>Answer</summary>

**D) Full-disk encryption** — At-rest protections secure stored data.

</details>

### 134. `D3-046` · Obj 3.3 · Scenario

Data moving between a browser and web server is protected by:

- **A)** TLS
- **B)** Data masking
- **C)** Tokenization vault
- **D)** BitLocker

<details><summary>Answer</summary>

**A) TLS** — TLS secures data in transit.

</details>

### 135. `D3-047` · Obj 3.3 · Scenario

EU regulators require that citizen data stored by a Canadian firm remain subject to EU law. The concept is:

- **A)** Data minimization
- **B)** Data sovereignty
- **C)** Data retention
- **D)** Data masking

<details><summary>Answer</summary>

**B) Data sovereignty** — Data is subject to the laws of where it resides/originates.

</details>

### 136. `D3-048` · Obj 3.3 · Scenario

A streaming service blocks content based on the user's country. This is:

- **A)** Tokenization
- **B)** Data masking
- **C)** Steganography
- **D)** Geolocation restriction

<details><summary>Answer</summary>

**D) Geolocation restriction** — Geographic restrictions limit by location.

</details>

### 137. `D3-052` · Obj 3.3 · Scenario

Developers need realistic test data without exposing real customer names. Best method?

- **A)** Full-disk encryption
- **B)** Data masking
- **C)** Steganography
- **D)** Hashing passwords

<details><summary>Answer</summary>

**B) Data masking** — Masking substitutes realistic fake values.

</details>

### 138. `D3-054` · Obj 3.3 · Scenario

To ensure only finance staff can open budget files, the admin sets NTFS permissions. This method is:

- **A)** Segmentation
- **B)** Obfuscation
- **C)** Permission restrictions
- **D)** Geolocation

<details><summary>Answer</summary>

**C) Permission restrictions** — Restricting access via permissions.

</details>

### 139. `D3-056` · Obj 3.3 · Scenario

Sensitive databases are placed in a separate network zone with strict firewall rules. Data protection method?

- **A)** Segmentation
- **B)** Hashing
- **C)** Masking
- **D)** Tokenization

<details><summary>Answer</summary>

**A) Segmentation** — Segmentation separates sensitive data.

</details>

### 140. `D3-059` · Obj 3.3 · Scenario

A contract dispute's evidence and correspondence are classified as:

- **A)** Public data
- **B)** Trade secret
- **C)** Financial data only
- **D)** Legal data

<details><summary>Answer</summary>

**D) Legal data** — Legal information has retention and privilege implications.

</details>

### 141. `D3-060` · Obj 3.4 · Scenario

A business needs operations restored within an hour of a disaster with current data. Best site?

- **A)** Hot site
- **B)** Cold site
- **C)** Mobile site with no data
- **D)** Warm site

<details><summary>Answer</summary>

**A) Hot site** — Hot sites are fully equipped and synced.

</details>

### 142. `D3-061` · Obj 3.4 · Scenario

A startup can tolerate several days of downtime and wants the cheapest recovery site. Best choice?

- **A)** Hot site
- **B)** Active-active cluster
- **C)** Warm site
- **D)** Cold site

<details><summary>Answer</summary>

**D) Cold site** — Cold sites have space and power only.

</details>

### 143. `D3-063` · Obj 3.4 · Scenario

Ransomware encrypted the primary DB and the encryption was instantly copied to the replica. Lesson?

- **A)** Use a cold site
- **B)** Add a UPS
- **C)** Use a WAF
- **D)** Replication is not a backup; keep versioned/offline backups

<details><summary>Answer</summary>

**D) Replication is not a backup; keep versioned/offline backups** — Replication copies corruption too.

</details>

### 144. `D3-065` · Obj 3.4 · Scenario

Restoring requires the last full backup plus every backup since then. Which backup type is in use?

- **A)** Differential
- **B)** Full only
- **C)** Snapshot
- **D)** Incremental

<details><summary>Answer</summary>

**D) Incremental** — Incrementals capture changes since the last backup of any type.

</details>

### 145. `D3-066` · Obj 3.4 · Scenario

Restore requires the last full backup plus only the most recent backup. Which type?

- **A)** Journaling
- **B)** Copy
- **C)** Differential
- **D)** Incremental

<details><summary>Answer</summary>

**C) Differential** — Differentials capture changes since the last full.

</details>

### 146. `D3-069` · Obj 3.4 · Scenario

A company places data centers in Montreal and Vancouver so one regional disaster doesn't stop operations. Concept?

- **A)** Capacity planning
- **B)** Journaling
- **C)** Geographic dispersion
- **D)** Platform diversity

<details><summary>Answer</summary>

**C) Geographic dispersion** — Spread sites across regions.

</details>

### 147. `D3-070` · Obj 3.4 · Scenario

Using both AWS and Azure so a single provider outage doesn't halt services is:

- **A)** Air gap
- **B)** Community cloud
- **C)** Multi-cloud
- **D)** Hybrid cloud

<details><summary>Answer</summary>

**C) Multi-cloud** — Multiple providers avoid vendor single points of failure.

</details>

### 148. `D3-074` · Obj 3.4 · Scenario

Planning ensures enough trained staff, hardware and bandwidth exist for peak season. This is:

- **A)** Geographic dispersion
- **B)** Change management
- **C)** COOP testing
- **D)** Capacity planning

<details><summary>Answer</summary>

**D) Capacity planning** — Covers people, technology and infrastructure.

</details>

### 149. `D3-076` · Obj 3.4 · Scenario

Backup tapes sent offsite contain unencrypted customer data and one is lost in transit. Which backup consideration was missed?

- **A)** Snapshots
- **B)** Journaling
- **C)** Encryption of backups
- **D)** Frequency

<details><summary>Answer</summary>

**C) Encryption of backups** — Backups must be encrypted.

</details>

### 150. `D3-078` · Obj 3.4 · Scenario

During a failover test, the secondary site took 9 hours to come online, but the RTO is 4 hours. What should happen?

- **A)** Accept since the test passed
- **B)** Lower the RTO to 2 hours
- **C)** Cancel future testing
- **D)** Improve the recovery design and retest

<details><summary>Answer</summary>

**D) Improve the recovery design and retest** — The test revealed a gap against RTO.

</details>

### 151. `D3-080` · Obj 3.4 · Scenario

The team wants recovery points every 15 minutes for a database. Which approach best fits?

- **A)** Weekly full backups
- **B)** Annual archives
- **C)** Frequent snapshots or log shipping/replication with versioned backups
- **D)** Monthly tapes

<details><summary>Answer</summary>

**C) Frequent snapshots or log shipping/replication with versioned backups** — Backup frequency drives achievable RPO.

</details>

### 152. `D3-081` · Obj 3.1 · Scenario

A company runs workloads in its own data center with full control but high capital cost. This is:

- **A)** Public cloud IaaS
- **B)** Serverless
- **C)** On-premises
- **D)** SaaS

<details><summary>Answer</summary>

**C) On-premises** — On-prem offers control at a cost.

</details>

### 153. `D3-082` · Obj 3.2 · Scenario

Wireless guest users must be kept away from corporate resources. Best design?

- **A)** Same VLAN with a strong PSK
- **B)** Separate guest VLAN/SSID with internet-only access
- **C)** Disable SSID broadcast
- **D)** WPA3 on the corporate SSID only

<details><summary>Answer</summary>

**B) Separate guest VLAN/SSID with internet-only access** — Security zones separate trust levels.

</details>

### 154. `D3-084` · Obj 3.3 · Scenario

DLP flags an email containing 50 credit card numbers leaving the company. What data state is being protected?

- **A)** At rest
- **B)** In transit
- **C)** In use
- **D)** Archived

<details><summary>Answer</summary>

**B) In transit** — Email leaving the network is in motion.

</details>

### 155. `D3-086` · Obj 3.2 · Scenario

A management VLAN for switches is reachable from user VLANs. What principle is violated?

- **A)** Key escrow
- **B)** Load balancing
- **C)** Security zones/segmentation
- **D)** Fail-open

<details><summary>Answer</summary>

**C) Security zones/segmentation** — Management traffic should be isolated.

</details>

### 156. `D3-087` · Obj 3.4 · Scenario

After a fire, systems are restored but staff don't know who to call. What should have been tested?

- **A)** Communication and roles in the DR plan via exercises
- **B)** Backup encryption
- **C)** Firewall fail mode
- **D)** Data masking

<details><summary>Answer</summary>

**A) Communication and roles in the DR plan via exercises** — Testing includes people and process, not just tech.

</details>

### 157. `D3-088` · Obj 3.2 · Scenario

A web server in the DMZ is compromised. Which design limits the attacker's ability to reach the internal database?

- **A)** A flat network with one firewall
- **B)** Placing the DB in the DMZ too
- **C)** Disabling the DMZ firewall logs
- **D)** A second firewall between the DMZ and internal network allowing only the required DB port from the web server

<details><summary>Answer</summary>

**D) A second firewall between the DMZ and internal network allowing only the required DB port from the web server** — Layered screened-subnet design restricts lateral movement.

</details>

### 158. `D3-089` · Obj 3.3 · Scenario

A company wants to keep only the minimum personal data needed for a service and delete the rest. Principle?

- **A)** Geofencing
- **B)** Data sovereignty
- **C)** Tokenization
- **D)** Data minimization

<details><summary>Answer</summary>

**D) Data minimization** — Collect and retain only what is necessary.

</details>

### 159. `D3-090` · Obj 3.1 · Scenario

A cloud workload must scale from 10 to 10,000 users in minutes during ticket sales. Which architecture consideration is this?

- **A)** Risk transference
- **B)** Inability to patch
- **C)** Power
- **D)** Scalability

<details><summary>Answer</summary>

**D) Scalability** — Elastic scaling is a key cloud consideration.

</details>

### 160. `D4-001` · Obj 4.1 · Scenario

A company wants every new Windows server deployed with the same hardened settings from CIS Benchmarks. First step?

- **A)** Establish a secure baseline
- **B)** Run a penetration test
- **C)** Deploy a honeypot
- **D)** Buy cyber insurance

<details><summary>Answer</summary>

**A) Establish a secure baseline** — Define the baseline, then deploy and maintain it.

</details>

### 161. `D4-003` · Obj 4.1 · Scenario

An enterprise wants each Wi-Fi user to authenticate with their own AD credentials. Best configuration?

- **A)** WPA3-Personal with a shared passphrase
- **B)** WPA3-Enterprise with 802.1X/RADIUS
- **C)** WEP with MAC filtering
- **D)** Open network with captive portal

<details><summary>Answer</summary>

**B) WPA3-Enterprise with 802.1X/RADIUS** — Enterprise mode uses individual credentials.

</details>

### 162. `D4-004` · Obj 4.1 · Scenario

Before deploying APs in a new office, the team measures signal strength to avoid dead zones and leakage outside. This is:

- **A)** War driving
- **B)** Port mirroring
- **C)** Penetration testing
- **D)** Site survey producing a heat map

<details><summary>Answer</summary>

**D) Site survey producing a heat map** — Surveys plan coverage and placement.

</details>

### 163. `D4-005` · Obj 4.1 · Scenario

Employees use personal phones for work email; IT must wipe only corporate data if lost. Deployment model and tool?

- **A)** Corporate-owned kiosk
- **B)** BYOD with MDM containerization
- **C)** CYOD with no policy
- **D)** COPE without MDM

<details><summary>Answer</summary>

**B) BYOD with MDM containerization** — BYOD requires separation of corporate data.

</details>

### 164. `D4-008` · Obj 4.1 · Scenario

Developers want to find insecure coding patterns in source code before compiling. Technique?

- **A)** Fuzzing in production
- **B)** Penetration testing
- **C)** Static code analysis (SAST)
- **D)** Dynamic analysis (DAST)

<details><summary>Answer</summary>

**C) Static code analysis (SAST)** — SAST analyzes code without running it.

</details>

### 165. `D4-009` · Obj 4.1 · Scenario

Users must be assured that a downloaded installer came from the vendor and wasn't modified. Control?

- **A)** Code signing
- **B)** Input validation
- **C)** Secure cookies
- **D)** Sandboxing

<details><summary>Answer</summary>

**A) Code signing** — Signatures prove publisher and integrity.

</details>

### 166. `D4-010` · Obj 4.1 · Scenario

A suspicious attachment is executed in an isolated environment to observe behavior. This is:

- **A)** Allow listing
- **B)** Static analysis
- **C)** Sandboxing
- **D)** Code signing

<details><summary>Answer</summary>

**C) Sandboxing** — Sandboxes contain execution.

</details>

### 167. `D4-012` · Obj 4.1 · Scenario

A form field accepting phone numbers rejects letters and enforces length server-side. This is:

- **A)** Code signing
- **B)** Sandboxing
- **C)** Input validation
- **D)** Output encoding only

<details><summary>Answer</summary>

**C) Input validation** — Validation stops malformed and malicious input.

</details>

### 168. `D4-014` · Obj 4.1 · Scenario

An embedded medical device can't be hardened further. Best compensating approach?

- **A)** Install EDR on it
- **B)** Expose it to the internet for vendor support
- **C)** Jailbreak it to patch
- **D)** Network segmentation and monitoring

<details><summary>Answer</summary>

**D) Network segmentation and monitoring** — Isolate what you can't harden.

</details>

### 169. `D4-016` · Obj 4.1 · Scenario

A cloud team uses policy-as-code to prevent anyone from creating storage buckets without encryption. This is hardening of:

- **A)** Mobile devices
- **B)** RTOS
- **C)** Cloud infrastructure
- **D)** Wireless APs

<details><summary>Answer</summary>

**C) Cloud infrastructure** — Cloud hardening via enforced policies.

</details>

### 170. `D4-018` · Obj 4.2 · Scenario

An old HDD containing PII is to be reused internally. Best action?

- **A)** Degaussing then reuse
- **B)** Physical shredding
- **C)** Quick format
- **D)** Sanitize by securely overwriting

<details><summary>Answer</summary>

**D) Sanitize by securely overwriting** — Sanitization allows reuse.

</details>

### 171. `D4-019` · Obj 4.2 · Scenario

SSDs with classified data must be disposed of permanently. Best method?

- **A)** Deleting partitions
- **B)** Quick format
- **C)** Degaussing
- **D)** Physical destruction (shredding/pulverizing)

<details><summary>Answer</summary>

**D) Physical destruction (shredding/pulverizing)** — Degaussing doesn't work on SSDs; destroy them.

</details>

### 172. `D4-021` · Obj 4.2 · Scenario

A disposal vendor shreds drives. What document should the company obtain?

- **A)** SLA
- **B)** Chain of custody form for court
- **C)** MOU
- **D)** Certificate of destruction

<details><summary>Answer</summary>

**D) Certificate of destruction** — Proves media was destroyed.

</details>

### 173. `D4-022` · Obj 4.2 · Scenario

Regulations require keeping financial records for seven years and then deleting them. This is governed by:

- **A)** Legal hold
- **B)** Acceptable use
- **C)** Change management
- **D)** Data retention policy

<details><summary>Answer</summary>

**D) Data retention policy** — Retention defines how long to keep data.

</details>

### 174. `D4-024` · Obj 4.2 · Scenario

Auditors find 40 laptops nobody can locate. Which process failed?

- **A)** Patch management
- **B)** Key escrow
- **C)** Change approval
- **D)** Asset tracking/inventory

<details><summary>Answer</summary>

**D) Asset tracking/inventory** — Inventory and enumeration track assets.

</details>

### 175. `D4-026` · Obj 4.2 · Scenario

Discovering all devices on the network, including unknown ones, is called:

- **A)** Attestation
- **B)** Tokenization
- **C)** Enumeration
- **D)** Degaussing

<details><summary>Answer</summary>

**C) Enumeration** — Enumeration finds assets.

</details>

### 176. `D4-027` · Obj 4.3 · Scenario

A vulnerability scan flags a vulnerability on a server, but investigation shows the patch is installed. This is a:

- **A)** True negative
- **B)** False negative
- **C)** True positive
- **D)** False positive

<details><summary>Answer</summary>

**D) False positive** — Reported but not actually present.

</details>

### 177. `D4-028` · Obj 4.3 · Scenario

A server was breached via a vulnerability the scanner never reported. This is a:

- **A)** False positive
- **B)** True negative
- **C)** False negative
- **D)** True positive

<details><summary>Answer</summary>

**C) False negative** — A real issue missed — the dangerous one.

</details>

### 178. `D4-033` · Obj 4.3 · Scenario

Two vulnerabilities have the same CVSS 9.8, but one is on an internet-facing server and the other on an isolated lab box. Prioritize based on:

- **A)** Alphabetical order
- **B)** Discovery date only
- **C)** Environmental factors and exposure
- **D)** Vendor name

<details><summary>Answer</summary>

**C) Environmental factors and exposure** — Context adjusts priority.

</details>

### 179. `D4-034` · Obj 4.3 · Scenario

After patching, the team runs the scanner again to confirm the fix. This is:

- **A)** Responsible disclosure
- **B)** Rescanning/validation
- **C)** Enumeration
- **D)** Exception handling

<details><summary>Answer</summary>

**B) Rescanning/validation** — Validation confirms remediation.

</details>

### 180. `D4-035` · Obj 4.3 · Scenario

A critical system can't be patched for 90 days due to vendor certification. Management formally approves the risk with an end date. This is:

- **A)** Transference
- **B)** Exception/exemption
- **C)** Rescanning
- **D)** False negative

<details><summary>Answer</summary>

**B) Exception/exemption** — Documented exception with compensating controls.

</details>

### 181. `D4-036` · Obj 4.3 · Scenario

A company pays independent researchers for reporting vulnerabilities in its app. This is:

- **A)** Bug bounty program
- **B)** Penetration test contract
- **C)** Red team exercise
- **D)** Threat hunting

<details><summary>Answer</summary>

**A) Bug bounty program** — Bug bounties reward responsible disclosure.

</details>

### 182. `D4-039` · Obj 4.3 · Scenario

Researchers monitor criminal forums for leaked company credentials. Source type?

- **A)** CASB logs
- **B)** Dark web intelligence
- **C)** Vendor bulletin
- **D)** Internal audit

<details><summary>Answer</summary>

**B) Dark web intelligence** — Dark web monitoring.

</details>

### 183. `D4-040` · Obj 4.3 · Scenario

Testing a running web application by sending crafted requests is:

- **A)** Package monitoring
- **B)** Dynamic analysis (DAST)
- **C)** Static analysis
- **D)** Code signing

<details><summary>Answer</summary>

**B) Dynamic analysis (DAST)** — DAST tests the running app.

</details>

### 184. `D4-041` · Obj 4.3 · Scenario

Developers want alerts when a third-party library they use gets a new CVE. Approach?

- **A)** Code signing
- **B)** Package/dependency monitoring (SCA)
- **C)** Legal hold
- **D)** Full-disk encryption

<details><summary>Answer</summary>

**B) Package/dependency monitoring (SCA)** — Track vulnerabilities in dependencies.

</details>

### 185. `D4-042` · Obj 4.3 · Scenario

A vulnerability can't be patched, so the team blocks the vulnerable port at the firewall and adds IPS signatures. This is:

- **A)** Decommissioning
- **B)** Compensating controls
- **C)** False positive tuning
- **D)** Risk transference

<details><summary>Answer</summary>

**B) Compensating controls** — Alternative controls reduce risk.

</details>

### 186. `D4-045` · Obj 4.3 · Scenario

A pentester, authorized under rules of engagement, exploits a vulnerability to prove impact. How does this differ from a vulnerability scan?

- **A)** It only lists CVEs
- **B)** It actively exploits to validate real impact
- **C)** It requires no authorization
- **D)** It's always passive

<details><summary>Answer</summary>

**B) It actively exploits to validate real impact** — Pentests exploit; scans identify.

</details>

### 187. `D4-047` · Obj 4.4 · Scenario

The SOC is overwhelmed by alerts from a rule that fires on routine admin activity. Best action?

- **A)** Ignore all alerts from that source forever
- **B)** Add more analysts only
- **C)** Disable the SIEM
- **D)** Tune the alert to reduce false positives

<details><summary>Answer</summary>

**D) Tune the alert to reduce false positives** — Alert tuning improves signal.

</details>

### 188. `D4-049` · Obj 4.4 · Scenario

Analysts need to know which internal hosts sent the most data to external IPs last week, without full packet content. Best source?

- **A)** Syslog from printers
- **B)** Antivirus logs
- **C)** NetFlow
- **D)** Full packet capture

<details><summary>Answer</summary>

**C) NetFlow** — NetFlow summarizes flows.

</details>

### 189. `D4-052` · Obj 4.4 · Scenario

Logs must be retained for one year for compliance, but the SIEM keeps 30 days hot. Solution?

- **A)** Delete after 30 days
- **B)** Print them
- **C)** Disable logging
- **D)** Archive older logs to cheaper storage

<details><summary>Answer</summary>

**D) Archive older logs to cheaper storage** — Archiving meets retention cost-effectively.

</details>

### 190. `D4-053` · Obj 4.4 · Scenario

DLP detects an employee uploading a spreadsheet of SSNs to personal cloud storage and blocks it. Tool category?

- **A)** SCAP
- **B)** NetFlow
- **C)** Data loss prevention
- **D)** SIEM

<details><summary>Answer</summary>

**C) Data loss prevention** — DLP enforces data movement policies.

</details>

### 191. `D4-055` · Obj 4.4 · Scenario

A host shows suspicious process behavior; the analyst wants to isolate it remotely and pull a process tree. Tool?

- **A)** NetFlow collector
- **B)** Vulnerability scanner
- **C)** EDR
- **D)** CASB

<details><summary>Answer</summary>

**C) EDR** — EDR provides endpoint visibility and response.

</details>

### 192. `D4-057` · Obj 4.4 · Scenario

A SIEM alert triggers automatic quarantine of the endpoint. This alert response is:

- **A)** Rescanning
- **B)** Quarantine
- **C)** Attestation
- **D)** Archiving

<details><summary>Answer</summary>

**B) Quarantine** — Response actions contain threats.

</details>

### 193. `D4-060` · Obj 4.5 · Scenario

Firewall rules: 1) allow any to web server port 443; 2) deny 203.0.113.5 any. Traffic from 203.0.113.5 to the web server on 443 is:

- **A)** Dropped by implicit deny
- **B)** Denied by rule 2
- **C)** Allowed, because rule 1 matches first
- **D)** Logged and quarantined

<details><summary>Answer</summary>

**C) Allowed, because rule 1 matches first** — Rules process top-down; first match wins.

</details>

### 194. `D4-063` · Obj 4.5 · Scenario

Employees must be blocked from gambling and malware sites even when working from home. Best approach?

- **A)** Agent-based web filtering
- **B)** Port security
- **C)** NetFlow
- **D)** Centralized proxy only on-prem

<details><summary>Answer</summary>

**A) Agent-based web filtering** — Agents enforce off-network.

</details>

### 195. `D4-064` · Obj 4.5 · Scenario

An organization blocks resolution of known malicious domains for all clients. Control?

- **A)** DNS filtering
- **B)** SPF
- **C)** WAF
- **D)** NAT

<details><summary>Answer</summary>

**A) DNS filtering** — Filtering at DNS stops connections early.

</details>

### 196. `D4-067` · Obj 4.5 · Scenario

Spoofed email using the company's domain keeps reaching customers. The company wants receivers to reject failures and send reports. Implement:

- **A)** DKIM only
- **B)** SPF only
- **C)** DMARC with p=reject
- **D)** S/MIME

<details><summary>Answer</summary>

**C) DMARC with p=reject** — DMARC sets policy and reporting on top of SPF/DKIM.

</details>

### 197. `D4-068` · Obj 4.5 · Scenario

Critical system files on a web server must generate alerts if modified. Tool?

- **A)** File integrity monitoring
- **B)** NetFlow
- **C)** Web filter
- **D)** DLP

<details><summary>Answer</summary>

**A) File integrity monitoring** — FIM detects unauthorized changes.

</details>

### 198. `D4-069` · Obj 4.5 · Scenario

Before a laptop joins the network, its patch level and AV status are checked; noncompliant devices go to a remediation VLAN. Tool?

- **A)** SIEM
- **B)** PAM
- **C)** DLP
- **D)** NAC

<details><summary>Answer</summary>

**D) NAC** — NAC enforces posture at admission.

</details>

### 199. `D4-070` · Obj 4.5 · Scenario

A user who normally downloads 50 MB per day suddenly downloads 30 GB from the file server. Which tool is best at detecting this?

- **A)** SPF
- **B)** Signature IDS
- **C)** Code signing
- **D)** UEBA

<details><summary>Answer</summary>

**D) UEBA** — User behavior analytics spots deviations.

</details>

### 200. `D4-072` · Obj 4.5 · Scenario

Admins still use Telnet to manage routers. Best replacement?

- **A)** SSH
- **B)** SNMPv1
- **C)** FTP
- **D)** HTTP

<details><summary>Answer</summary>

**A) SSH** — SSH encrypts management sessions.

</details>

### 201. `D4-073` · Obj 4.5 · Scenario

A web server still accepts HTTP on port 80 for login pages. Best fix?

- **A)** Disable TLS
- **B)** Use FTP
- **C)** Use port 8080
- **D)** Redirect to HTTPS on 443 and enable HSTS

<details><summary>Answer</summary>

**D) Redirect to HTTPS on 443 and enable HSTS** — Encrypt in transit.

</details>

### 202. `D4-074` · Obj 4.5 · Scenario

Directory queries carry credentials in cleartext over port 389. Best fix?

- **A)** Use TFTP
- **B)** Use SNMP
- **C)** Disable Kerberos
- **D)** Use LDAPS on 636

<details><summary>Answer</summary>

**D) Use LDAPS on 636** — LDAPS encrypts LDAP.

</details>

### 203. `D4-075` · Obj 4.5 · Scenario

Network monitoring uses SNMPv2c community strings. Best upgrade?

- **A)** SNMPv1
- **B)** Telnet
- **C)** NetBIOS
- **D)** SNMPv3

<details><summary>Answer</summary>

**D) SNMPv3** — v3 adds authentication and encryption.

</details>

### 204. `D4-079` · Obj 4.5 · Scenario

Admins need secure file transfers to replace FTP, using an existing SSH infrastructure. Best protocol?

- **A)** SFTP
- **B)** FTPS
- **C)** TFTP
- **D)** SMB 1.0

<details><summary>Answer</summary>

**A) SFTP** — SFTP runs over SSH port 22.

</details>

### 205. `D4-081` · Obj 4.5 · Scenario

A screened subnet hosts the company mail relay. Which firewall rule is appropriate?

- **A)** Deny all to the DMZ including mail
- **B)** Allow inbound RDP from any
- **C)** Allow inbound TCP 25 to the relay only
- **D)** Allow all inbound to the LAN

<details><summary>Answer</summary>

**C) Allow inbound TCP 25 to the relay only** — Open only required ports to specific hosts.

</details>

### 206. `D4-083` · Obj 4.6 · Scenario

A new hire needs access on day one, and a departing employee's access must end at termination. Which processes cover this?

- **A)** Provisioning and de-provisioning
- **B)** Attestation and auditing
- **C)** Key rotation
- **D)** Federation and SSO

<details><summary>Answer</summary>

**A) Provisioning and de-provisioning** — Lifecycle management of accounts.

</details>

### 207. `D4-084` · Obj 4.6 · Scenario

Users log in once and access email, HR and CRM without re-authenticating. This is:

- **A)** Federation between two companies only
- **B)** Password vaulting
- **C)** Single sign-on
- **D)** MFA

<details><summary>Answer</summary>

**C) Single sign-on** — SSO reduces repeated logins.

</details>

### 208. `D4-085` · Obj 4.6 · Scenario

A university's students access a partner library's portal using their own university credentials. This is:

- **A)** PAM
- **B)** Rule-based access
- **C)** Local accounts
- **D)** Federation

<details><summary>Answer</summary>

**D) Federation** — Trust between separate organizations.

</details>

### 209. `D4-087` · Obj 4.6 · Scenario

A mobile app wants to access a user's Google Calendar without receiving the user's password. Protocol?

- **A)** OAuth
- **B)** LDAP
- **C)** Kerberos
- **D)** RADIUS

<details><summary>Answer</summary>

**A) OAuth** — OAuth delegates authorization via tokens.

</details>

### 210. `D4-091` · Obj 4.6 · Scenario

All nurses get the same EHR permissions because of their job function. Model?

- **A)** DAC
- **B)** MAC
- **C)** RBAC
- **D)** Rule-based

<details><summary>Answer</summary>

**C) RBAC** — Role-based access.

</details>

### 211. `D4-092` · Obj 4.6 · Scenario

Access is granted only if the user is in Finance, on a managed device, in Canada, during business hours. Model?

- **A)** ABAC
- **B)** DAC
- **C)** MAC
- **D)** RBAC

<details><summary>Answer</summary>

**A) ABAC** — Attribute-based policies combine multiple attributes.

</details>

### 212. `D4-093` · Obj 4.6 · Scenario

Contractors can only log in between 8 AM and 6 PM. This is:

- **A)** Attestation
- **B)** Time-of-day restriction (rule-based)
- **C)** Federation
- **D)** MAC

<details><summary>Answer</summary>

**B) Time-of-day restriction (rule-based)** — Rules based on conditions.

</details>

### 213. `D4-094` · Obj 4.6 · Scenario

Each quarter, managers review and confirm their staff's access rights. This is:

- **A)** Identity proofing
- **B)** Provisioning
- **C)** Access attestation/recertification
- **D)** Federation

<details><summary>Answer</summary>

**C) Access attestation/recertification** — Periodic review prevents privilege creep.

</details>

### 214. `D4-095` · Obj 4.6 · Scenario

Before issuing credentials, the bank verifies a new customer's government ID. This is:

- **A)** Identity proofing
- **B)** Authorization
- **C)** Accounting
- **D)** Federation

<details><summary>Answer</summary>

**A) Identity proofing** — Confirming a person is who they claim.

</details>

### 215. `D4-096` · Obj 4.6 · Scenario

A login requires a password and a security question. Is this MFA?

- **A)** No, both are something you know
- **B)** Yes, because the question changes
- **C)** Yes, two factors
- **D)** Only if over TLS

<details><summary>Answer</summary>

**A) No, both are something you know** — Same factor type twice isn't MFA.

</details>

### 216. `D4-097` · Obj 4.6 · Scenario

A login requires a password and a code from an authenticator app. Factors?

- **A)** Something you are and something you know
- **B)** Something you know and something you have
- **C)** Two things you know
- **D)** Somewhere you are and something you have

<details><summary>Answer</summary>

**B) Something you know and something you have** — App on a phone = possession.

</details>

### 217. `D4-099` · Obj 4.6 · Scenario

Access is denied when login originates outside the corporate geofence. Factor used?

- **A)** Somewhere you are
- **B)** Something you know
- **C)** Something you are
- **D)** Something you have

<details><summary>Answer</summary>

**A) Somewhere you are** — Location factor.

</details>

### 218. `D4-104` · Obj 4.6 · Scenario

Admins check out the domain admin password from a vault, which is rotated after each use and sessions are recorded. Solution?

- **A)** Privileged access management
- **B)** DLP
- **C)** NAC
- **D)** SSO

<details><summary>Answer</summary>

**A) Privileged access management** — PAM controls privileged accounts.

</details>

### 219. `D4-105` · Obj 4.6 · Scenario

An engineer receives admin rights only for the two-hour change window, then they are revoked automatically. This is:

- **A)** Just-in-time permissions
- **B)** Role explosion
- **C)** Standing privileges
- **D)** Federation

<details><summary>Answer</summary>

**A) Just-in-time permissions** — JIT reduces standing privilege.

</details>

### 220. `D4-107` · Obj 4.6 · Scenario

A help desk needs to ensure admins can't use the same privileged password indefinitely. Feature?

- **A)** Longer screen lock
- **B)** Guest accounts
- **C)** Password vaulting with automatic rotation
- **D)** Password hints

<details><summary>Answer</summary>

**C) Password vaulting with automatic rotation** — PAM vaulting rotates secrets.

</details>

### 221. `D4-109` · Obj 4.6 · Scenario

A company's IAM must work across cloud apps from multiple vendors using standard protocols. Concern?

- **A)** Degaussing
- **B)** Interoperability
- **C)** Data sovereignty
- **D)** Fail-open

<details><summary>Answer</summary>

**B) Interoperability** — Standards like SAML/OIDC/SCIM enable interoperability.

</details>

### 222. `D4-110` · Obj 4.6 · Scenario

Users accumulate permissions as they change roles over years. This problem is:

- **A)** Least privilege
- **B)** Job rotation
- **C)** Separation of duties
- **D)** Privilege creep

<details><summary>Answer</summary>

**D) Privilege creep** — Fix with attestation and de-provisioning.

</details>

### 223. `D4-111` · Obj 4.7 · Scenario

New hires automatically get accounts, groups, and a laptop ticket from an HR system trigger. Benefit?

- **A)** No need for policy
- **B)** Single point of failure eliminated entirely
- **C)** Efficiency and consistent provisioning
- **D)** Increased technical debt

<details><summary>Answer</summary>

**C) Efficiency and consistent provisioning** — Automation speeds and standardizes.

</details>

### 224. `D4-113` · Obj 4.7 · Scenario

Guard rails in cloud automation prevent developers from deploying public databases. This use case is:

- **A)** Enforcing baselines with guard rails
- **B)** Escalation
- **C)** Threat hunting
- **D)** Ticket creation

<details><summary>Answer</summary>

**A) Enforcing baselines with guard rails** — Guard rails block noncompliant actions.

</details>

### 225. `D4-115` · Obj 4.7 · Scenario

A phishing report automatically triggers URL detonation, mailbox search and deletion of matching emails. Technology?

- **A)** SOAR playbook
- **B)** SCAP
- **C)** DLP
- **D)** NetFlow

<details><summary>Answer</summary>

**A) SOAR playbook** — Automated orchestration.

</details>

### 226. `D4-118` · Obj 4.7 · Scenario

CI pipeline automatically runs security tests on every commit. Use case?

- **A)** Legal hold
- **B)** Continuous integration and testing
- **C)** Decommissioning
- **D)** Ticket escalation

<details><summary>Answer</summary>

**B) Continuous integration and testing** — Shift-left security.

</details>

### 227. `D4-119` · Obj 4.7 · Scenario

A critical alert unacknowledged for 15 minutes automatically pages the on-call manager. Use case?

- **A)** Enabling services
- **B)** Guard rails
- **C)** Escalation
- **D)** Provisioning

<details><summary>Answer</summary>

**C) Escalation** — Automated escalation.

</details>

### 228. `D4-122` · Obj 4.8 · Scenario

Ransomware is spreading; the analyst disconnects affected VLANs from the core switch. Phase?

- **A)** Lessons learned
- **B)** Eradication
- **C)** Recovery
- **D)** Containment

<details><summary>Answer</summary>

**D) Containment** — Stop the spread first.

</details>

### 229. `D4-123` · Obj 4.8 · Scenario

After containment, the team removes malware and closes the exploited vulnerability. Phase?

- **A)** Recovery
- **B)** Analysis
- **C)** Preparation
- **D)** Eradication

<details><summary>Answer</summary>

**D) Eradication** — Eradication removes the root cause.

</details>

### 230. `D4-124` · Obj 4.8 · Scenario

Systems are restored from clean backups and monitored before returning to production. Phase?

- **A)** Eradication
- **B)** Detection
- **C)** Containment
- **D)** Recovery

<details><summary>Answer</summary>

**D) Recovery** — Recovery returns to normal operations.

</details>

### 231. `D4-125` · Obj 4.8 · Scenario

Two weeks after an incident, the team meets to identify what went wrong and update the playbook. Phase?

- **A)** Containment
- **B)** Lessons learned
- **C)** Preparation
- **D)** Analysis

<details><summary>Answer</summary>

**B) Lessons learned** — Post-incident review.

</details>

### 232. `D4-126` · Obj 4.8 · Scenario

Creating playbooks, training staff and deploying logging before any incident is:

- **A)** Preparation
- **B)** Detection
- **C)** Recovery
- **D)** Lessons learned

<details><summary>Answer</summary>

**A) Preparation** — Preparation happens first.

</details>

### 233. `D4-127` · Obj 4.8 · Scenario

Analysts proactively search logs for signs of a known APT's techniques without any alert. This is:

- **A)** Tabletop exercise
- **B)** Threat hunting
- **C)** Rescanning
- **D)** Incident containment

<details><summary>Answer</summary>

**B) Threat hunting** — Hunting assumes compromise and seeks it.

</details>

### 234. `D4-129` · Obj 4.8 · Scenario

Litigation is expected; legal instructs IT to stop deleting relevant emails. This is a:

- **A)** Legal hold
- **B)** Chain of custody
- **C)** E-discovery
- **D)** Data retention purge

<details><summary>Answer</summary>

**A) Legal hold** — Legal hold preserves potential evidence.

</details>

### 235. `D4-130` · Obj 4.8 · Scenario

A forensic analyst records every person who handled a seized drive, with dates and signatures. This is:

- **A)** Preservation only
- **B)** Legal hold
- **C)** Chain of custody
- **D)** Acquisition

<details><summary>Answer</summary>

**C) Chain of custody** — Documented handling proves evidence integrity.

</details>

### 236. `D4-131` · Obj 4.8 · Scenario

Evidence was imaged and hashed, but there is no record of who handled the drive between seizure and the lab. The defense challenges it. What is missing?

- **A)** Order of volatility
- **B)** Backout plan
- **C)** Chain of custody documentation
- **D)** Legal hold notice

<details><summary>Answer</summary>

**C) Chain of custody documentation** — Gaps in custody undermine admissibility.

</details>

### 237. `D4-133` · Obj 4.8 · Scenario

An analyst arrives at a live compromised server. Collect which first?

- **A)** Memory (RAM) contents
- **B)** Remote syslog
- **C)** Backup tapes
- **D)** Disk image

<details><summary>Answer</summary>

**A) Memory (RAM) contents** — RAM is lost on power-off (registers/cache are rarely practical).

</details>

### 238. `D4-135` · Obj 4.8 · Scenario

Before analysis, the investigator computes SHA-256 of the original drive and the image. Purpose?

- **A)** Compress the image
- **B)** Remove malware
- **C)** Prove the image is an exact, unaltered copy
- **D)** Encrypt the evidence

<details><summary>Answer</summary>

**C) Prove the image is an exact, unaltered copy** — Matching hashes verify integrity.

</details>

### 239. `D4-137` · Obj 4.8 · Scenario

The IR team conducts a discussion-based walkthrough of a ransomware scenario with executives. This is a:

- **A)** Tabletop exercise
- **B)** Failover test
- **C)** Penetration test
- **D)** Simulation

<details><summary>Answer</summary>

**A) Tabletop exercise** — Tabletops validate plans through discussion.

</details>

### 240. `D4-138` · Obj 4.8 · Scenario

A realistic exercise where the red team actually launches phishing and the blue team responds live is a:

- **A)** Audit
- **B)** Walkthrough review
- **C)** Simulation
- **D)** Tabletop

<details><summary>Answer</summary>

**C) Simulation** — Simulations involve hands-on activity.

</details>

### 241. `D4-140` · Obj 4.8 · Scenario

During analysis the team classifies the incident severity and decides who to notify. This activity is:

- **A)** Lessons learned
- **B)** Eradication
- **C)** Triage within analysis
- **D)** Recovery

<details><summary>Answer</summary>

**C) Triage within analysis** — Triage prioritizes incidents.

</details>

### 242. `D4-142` · Obj 4.8 · Scenario

A forensic report is written summarizing findings, timeline and methods for management and legal. This is:

- **A)** Acquisition
- **B)** Reporting
- **C)** Preservation
- **D)** Legal hold

<details><summary>Answer</summary>

**B) Reporting** — Reporting communicates outcomes.

</details>

### 243. `D4-144` · Obj 4.9 · Scenario

An analyst needs to see the exact payload a compromised host sent to a C2 server. Best data source?

- **A)** Packet capture
- **B)** Firewall allow logs
- **C)** Vulnerability scan
- **D)** NetFlow

<details><summary>Answer</summary>

**A) Packet capture** — Only PCAP contains full content.

</details>

### 244. `D4-145` · Obj 4.9 · Scenario

To determine which user logged into a Windows server at 2 AM, check:

- **A)** Web proxy logs
- **B)** Windows Security event logs
- **C)** NetFlow records
- **D)** DNS logs

<details><summary>Answer</summary>

**B) Windows Security event logs** — Authentication events are in OS security logs.

</details>

### 245. `D4-146` · Obj 4.9 · Scenario

The analyst wants to know if a blocked outbound connection to a malicious IP was attempted. Best source?

- **A)** Application logs
- **B)** Certificate logs
- **C)** Vulnerability scan
- **D)** Firewall logs

<details><summary>Answer</summary>

**D) Firewall logs** — Firewall logs record allowed/denied connections.

</details>

### 246. `D4-147` · Obj 4.9 · Scenario

An IPS alert shows SQL injection attempts against the web app. To confirm whether queries succeeded, check:

- **A)** NetFlow only
- **B)** Printer logs
- **C)** Badge reader logs
- **D)** Application/web server and database logs

<details><summary>Answer</summary>

**D) Application/web server and database logs** — App logs show how requests were handled.

</details>

### 247. `D4-148` · Obj 4.9 · Scenario

An email's true sending server must be identified. Best source?

- **A)** Email headers (metadata)
- **B)** Firewall rule base
- **C)** Asset inventory
- **D)** CVSS score

<details><summary>Answer</summary>

**A) Email headers (metadata)** — Headers contain routing data.

</details>

### 248. `D4-149` · Obj 4.9 · Scenario

A document claims to be written in 2019, but the analyst suspects it was created recently. Check:

- **A)** SNMP traps
- **B)** SPF records
- **C)** NetFlow
- **D)** File metadata

<details><summary>Answer</summary>

**D) File metadata** — Metadata includes creation/modification times.

</details>

### 249. `D4-150` · Obj 4.9 · Scenario

The CISO wants a real-time view of open critical vulnerabilities and incidents trending over time. Best source?

- **A)** Raw syslog
- **B)** Badge logs
- **C)** Packet captures
- **D)** Dashboards

<details><summary>Answer</summary>

**D) Dashboards** — Dashboards summarize for oversight.

</details>

### 250. `D4-151` · Obj 4.9 · Scenario

An endpoint log shows a process launched by a user downloading a file from an unusual domain. Which log type is this?

- **A)** IPS log
- **B)** Firewall log
- **C)** Network log
- **D)** Endpoint log

<details><summary>Answer</summary>

**D) Endpoint log** — Endpoint/EDR logs record process activity.

</details>

### 251. `D4-152` · Obj 4.9 · Scenario

A vulnerability scan report showed the exploited server was missing a patch for 60 days. How does this support the investigation?

- **A)** It explains the likely entry vector and timeline
- **B)** It replaces chain of custody
- **C)** It shows the payload content
- **D)** It proves who the attacker was

<details><summary>Answer</summary>

**A) It explains the likely entry vector and timeline** — Scan data contextualizes the breach.

</details>

### 252. `D4-153` · Obj 4.9 · Scenario

An analyst correlates VPN logs with badge access to show a user was physically in the office while their VPN account was active from overseas. This indicates:

- **A)** Compromised credentials
- **B)** Normal remote work
- **C)** False positive in badge logs
- **D)** Shadow IT

<details><summary>Answer</summary>

**A) Compromised credentials** — Conflicting sources reveal misuse.

</details>

### 253. `D4-155` · Obj 4.9 · Scenario

Automated weekly reports show failed logins rising steadily on the VPN. This data source supports:

- **A)** Recovering deleted files
- **B)** Proving malware family
- **C)** Identifying a trend such as an ongoing brute-force campaign
- **D)** Showing packet payloads

<details><summary>Answer</summary>

**C) Identifying a trend such as an ongoing brute-force campaign** — Automated reports reveal patterns.

</details>

### 254. `D4-156` · Obj 4.9 · Scenario

An analyst checks the OS-specific security log on a Linux server for sudo usage. Which file is typical?

- **A)** /var/www/html
- **B)** /etc/passwd
- **C)** /var/log/auth.log (or secure)
- **D)** /boot/grub

<details><summary>Answer</summary>

**C) /var/log/auth.log (or secure)** — Linux authentication events.

</details>

### 255. `D4-157` · Obj 4.9 · Scenario

An IDS log shows the same signature hits at 03:00 daily from a backup server. Most likely?

- **A)** A worm outbreak
- **B)** A benign process triggering a false positive to tune
- **C)** Impossible travel
- **D)** An APT

<details><summary>Answer</summary>

**B) A benign process triggering a false positive to tune** — Recurring predictable hits suggest a tuning need.

</details>

### 256. `D4-158` · Obj 4.1 · Scenario

A kiosk must only run a single browser application and nothing else. Best technique?

- **A)** Application allow listing (kiosk mode)
- **B)** Sandboxing user files
- **C)** DNS filtering
- **D)** Antivirus

<details><summary>Answer</summary>

**A) Application allow listing (kiosk mode)** — Restrict to approved application.

</details>

### 257. `D4-160` · Obj 4.5 · Scenario

Unauthorized devices keep connecting to switch ports in a lobby. Quick switch-level control?

- **A)** SAML
- **B)** SPF records
- **C)** DKIM
- **D)** Port security limiting MAC addresses / disabling unused ports

<details><summary>Answer</summary>

**D) Port security limiting MAC addresses / disabling unused ports** — Port security restricts devices per port.

</details>

### 258. `D4-161` · Obj 4.6 · Scenario

A user can create purchase orders but not approve them. This principle is:

- **A)** Job rotation
- **B)** Separation of duties
- **C)** Federation
- **D)** Least privilege only

<details><summary>Answer</summary>

**B) Separation of duties** — Splitting critical tasks prevents fraud.

</details>

### 259. `D4-162` · Obj 4.8 · Scenario

During containment, the team must decide whether to power off an infected server. Concern?

- **A)** Breaking the CRL
- **B)** Losing the backup
- **C)** Violating SPF
- **D)** Losing volatile evidence in RAM

<details><summary>Answer</summary>

**D) Losing volatile evidence in RAM** — Capture memory before shutting down.

</details>

### 260. `D4-163` · Obj 4.4 · Scenario

Logs from different systems show inconsistent timestamps, making correlation difficult. Fix?

- **A)** Increase log size
- **B)** Disable logging on some systems
- **C)** Synchronize clocks with NTP
- **D)** Use TFTP

<details><summary>Answer</summary>

**C) Synchronize clocks with NTP** — Accurate timestamps are essential.

</details>

### 261. `D4-164` · Obj 4.3 · Scenario

A new web server isn't in the scanner's target list and is never assessed. What process failed?

- **A)** CVSS scoring
- **B)** Asset inventory feeding vulnerability management
- **C)** Rescanning
- **D)** Responsible disclosure

<details><summary>Answer</summary>

**B) Asset inventory feeding vulnerability management** — You can't scan what you don't know exists.

</details>

### 262. `D5-001` · Obj 5.1 · Scenario

A document states "All workstations must use AES-256 full-disk encryption and 14-character minimum passwords." This is a:

- **A)** Procedure
- **B)** Standard
- **C)** Policy
- **D)** Guideline

<details><summary>Answer</summary>

**B) Standard** — Specific, measurable, mandatory requirement.

</details>

### 263. `D5-002` · Obj 5.1 · Scenario

A document states "The organization will protect the confidentiality of customer data." This is a:

- **A)** Procedure
- **B)** Policy
- **C)** Guideline
- **D)** Standard

<details><summary>Answer</summary>

**B) Policy** — High-level statement of intent.

</details>

### 264. `D5-003` · Obj 5.1 · Scenario

A document lists steps 1-12 to onboard a new employee's accounts. This is a:

- **A)** Procedure
- **B)** Policy
- **C)** Standard
- **D)** Guideline

<details><summary>Answer</summary>

**A) Procedure** — Step-by-step instructions.

</details>

### 265. `D5-004` · Obj 5.1 · Scenario

A document recommends, but doesn't require, using a password manager. This is a:

- **A)** Policy
- **B)** Procedure
- **C)** Guideline
- **D)** Standard

<details><summary>Answer</summary>

**C) Guideline** — Guidelines are advisory.

</details>

### 266. `D5-006` · Obj 5.1 · Scenario

An employee is fired for running a crypto miner on a work laptop. Which policy did they likely violate?

- **A)** Acceptable use policy
- **B)** Data retention policy
- **C)** Business continuity policy
- **D)** Change management policy

<details><summary>Answer</summary>

**A) Acceptable use policy** — AUP defines permitted use of company resources.

</details>

### 267. `D5-008` · Obj 5.1 · Scenario

A new state privacy law forces the company to update its data handling policies. This is an example of:

- **A)** Internal monitoring
- **B)** Change advisory board
- **C)** External regulatory consideration
- **D)** Gap tolerance

<details><summary>Answer</summary>

**C) External regulatory consideration** — External considerations drive governance.

</details>

### 268. `D5-010` · Obj 5.1 · Scenario

IT staff perform backups, apply encryption and manage access per the owner's decisions. Role?

- **A)** Data subject
- **B)** Data custodian
- **C)** Data controller
- **D)** Data owner

<details><summary>Answer</summary>

**B) Data custodian** — Custodians handle day-to-day protection.

</details>

### 269. `D5-011` · Obj 5.1 · Scenario

Under GDPR, a retailer decides why and how customer data is processed. Role?

- **A)** Subject
- **B)** Processor
- **C)** Custodian
- **D)** Controller

<details><summary>Answer</summary>

**D) Controller** — The controller determines purposes and means.

</details>

### 270. `D5-012` · Obj 5.1 · Scenario

A payroll vendor processes employee data on behalf of a company. Vendor's role?

- **A)** Processor
- **B)** Data subject
- **C)** Owner
- **D)** Controller

<details><summary>Answer</summary>

**A) Processor** — Processors act on the controller's instructions.

</details>

### 271. `D5-015` · Obj 5.1 · Scenario

A large multinational has each business unit set its own security policies. Governance structure?

- **A)** Matrix risk
- **B)** Decentralized
- **C)** Federated SSO
- **D)** Centralized

<details><summary>Answer</summary>

**B) Decentralized** — Decentralized governance distributes authority.

</details>

### 272. `D5-018` · Obj 5.1 · Scenario

A board-level committee oversees cybersecurity strategy and receives quarterly risk reports. This is part of:

- **A)** Incident containment
- **B)** Change implementation
- **C)** Governance structure
- **D)** Vulnerability scanning

<details><summary>Answer</summary>

**C) Governance structure** — Boards and committees provide oversight.

</details>

### 273. `D5-020` · Obj 5.1 · Scenario

Which document type would describe the organization's approach to restoring operations after a hurricane?

- **A)** Code of conduct
- **B)** Disaster recovery policy/plan
- **C)** Password standard
- **D)** AUP

<details><summary>Answer</summary>

**B) Disaster recovery policy/plan** — DR covers restoration of IT after disasters.

</details>

### 274. `D5-021` · Obj 5.2 · Scenario

A server is worth $50,000 and a flood would destroy 60% of it. What is the SLE?

- **A)** $83,333
- **B)** $20,000
- **C)** $50,000
- **D)** $30,000

<details><summary>Answer</summary>

**D) $30,000** — SLE = AV × EF = 50,000 × 0.6.

</details>

### 275. `D5-022` · Obj 5.2 · Scenario

SLE is $15,000 and the event occurs twice per year. What is the ALE?

- **A)** $7,500
- **B)** $30,000
- **C)** $45,000
- **D)** $15,000

<details><summary>Answer</summary>

**B) $30,000** — ALE = SLE × ARO = 15,000 × 2. Multiply, don't divide.

</details>

### 276. `D5-023` · Obj 5.2 · Scenario

A risk occurs once every 4 years. What is the ARO?

- **A)** 1
- **B)** 0.25
- **C)** 4
- **D)** 0.4

<details><summary>Answer</summary>

**B) 0.25** — ARO = 1/4.

</details>

### 277. `D5-024` · Obj 5.2 · Scenario

SLE is $40,000 and the event happens once every 5 years. ALE?

- **A)** $5,000
- **B)** $200,000
- **C)** $8,000
- **D)** $40,000

<details><summary>Answer</summary>

**C) $8,000** — 40,000 × 0.2.

</details>

### 278. `D5-025` · Obj 5.2 · Scenario

An asset worth $200,000 has an EF of 25% and ARO of 0.5. ALE?

- **A)** $12,500
- **B)** $100,000
- **C)** $25,000
- **D)** $50,000

<details><summary>Answer</summary>

**C) $25,000** — SLE 50,000 × 0.5.

</details>

### 279. `D5-026` · Obj 5.2 · Scenario

ALE is $12,000 and ARO is 3. What is the SLE?

- **A)** $36,000
- **B)** $3,000
- **C)** $12,000
- **D)** $4,000

<details><summary>Answer</summary>

**D) $4,000** — SLE = ALE ÷ ARO.

</details>

### 280. `D5-027` · Obj 5.2 · Scenario

A control costs $20,000 per year and reduces ALE from $50,000 to $10,000. Is it justified financially?

- **A)** Only if ARO is 0
- **B)** No, it costs more than it saves
- **C)** Yes, it saves $40,000 in expected loss for $20,000
- **D)** Cannot be determined

<details><summary>Answer</summary>

**C) Yes, it saves $40,000 in expected loss for $20,000** — Value = (50k-10k) - 20k = $20k net benefit.

</details>

### 281. `D5-029` · Obj 5.2 · Scenario

The company buys cyber insurance to cover ransomware losses. Risk response?

- **A)** Accept
- **B)** Avoid
- **C)** Transfer
- **D)** Mitigate

<details><summary>Answer</summary>

**C) Transfer** — Insurance shifts financial impact.

</details>

### 282. `D5-030` · Obj 5.2 · Scenario

A company stops offering an online payment feature because the risk is too high. Response?

- **A)** Avoid
- **B)** Transfer
- **C)** Mitigate
- **D)** Accept

<details><summary>Answer</summary>

**A) Avoid** — Eliminating the activity avoids the risk.

</details>

### 283. `D5-031` · Obj 5.2 · Scenario

Management signs off that a low-impact risk will be monitored but not fixed because remediation cost exceeds the loss. Response?

- **A)** Accept
- **B)** Mitigate
- **C)** Transfer
- **D)** Avoid

<details><summary>Answer</summary>

**A) Accept** — Formal acceptance of residual risk.

</details>

### 284. `D5-032` · Obj 5.2 · Scenario

MFA is deployed to reduce the likelihood of account takeover. Response?

- **A)** Transfer
- **B)** Mitigate
- **C)** Accept
- **D)** Avoid

<details><summary>Answer</summary>

**B) Mitigate** — Controls reduce likelihood or impact.

</details>

### 285. `D5-037` · Obj 5.2 · Scenario

A startup aggressively adopts new tech accepting higher risk for growth. Its risk appetite is:

- **A)** Conservative
- **B)** Expansionary
- **C)** Avoidant
- **D)** Neutral

<details><summary>Answer</summary>

**B) Expansionary** — Expansionary appetite accepts more risk.

</details>

### 286. `D5-038` · Obj 5.2 · Scenario

A bank accepts very little risk and prioritizes stability. Its appetite is:

- **A)** Aggressive
- **B)** Expansionary
- **C)** Neutral
- **D)** Conservative

<details><summary>Answer</summary>

**D) Conservative** — Conservative = low risk.

</details>

### 287. `D5-041` · Obj 5.2 · Scenario

Business leaders determine the payroll system must be restored within 8 hours. This is the:

- **A)** MTBF
- **B)** RPO
- **C)** RTO
- **D)** MTTR

<details><summary>Answer</summary>

**C) RTO** — Recovery Time Objective.

</details>

### 288. `D5-042` · Obj 5.2 · Scenario

The business can tolerate losing at most 1 hour of order data. This is the:

- **A)** RPO
- **B)** RTO
- **C)** ALE
- **D)** MTTR

<details><summary>Answer</summary>

**A) RPO** — Recovery Point Objective = acceptable data loss.

</details>

### 289. `D5-043` · Obj 5.2 · Scenario

Backups run every 24 hours but the RPO is 4 hours. What is the issue?

- **A)** RTO is too long
- **B)** Backup frequency doesn't meet the RPO
- **C)** ALE is miscalculated
- **D)** MTBF is too high

<details><summary>Answer</summary>

**B) Backup frequency doesn't meet the RPO** — More frequent backups or replication needed.

</details>

### 290. `D5-048` · Obj 5.2 · Scenario

A risk assessment is triggered immediately after a major acquisition. Assessment type?

- **A)** Recurring
- **B)** Scheduled annual
- **C)** Continuous
- **D)** Ad hoc

<details><summary>Answer</summary>

**D) Ad hoc** — Event-driven, outside the regular cycle.

</details>

### 291. `D5-050` · Obj 5.2 · Scenario

A risk's likelihood is "high" and impact "high" on the matrix. Next step typically?

- **A)** Prioritize treatment and assign an owner
- **B)** Ignore it
- **C)** Transfer automatically
- **D)** Delete from register

<details><summary>Answer</summary>

**A) Prioritize treatment and assign an owner** — High/high risks get immediate attention.

</details>

### 292. `D5-053` · Obj 5.3 · Scenario

A contract allows the company to inspect the cloud vendor's security practices on demand. Clause?

- **A)** Non-compete
- **B)** Right-to-audit
- **C)** Indemnification
- **D)** Force majeure

<details><summary>Answer</summary>

**B) Right-to-audit** — Right to audit supports vendor assessment.

</details>

### 293. `D5-054` · Obj 5.3 · Scenario

An agreement guarantees 99.95% uptime with service credits if missed. This is a(n):

- **A)** NDA
- **B)** SLA
- **C)** MOU
- **D)** BPA

<details><summary>Answer</summary>

**B) SLA** — Measurable performance + penalties.

</details>

### 294. `D5-055` · Obj 5.3 · Scenario

Two universities sign a document expressing intent to collaborate on research, without binding obligations. This is a(n):

- **A)** SOW
- **B)** MSA
- **C)** MOU
- **D)** SLA

<details><summary>Answer</summary>

**C) MOU** — Memorandum of understanding = intent.

</details>

### 295. `D5-056` · Obj 5.3 · Scenario

An overarching contract with a consulting firm sets terms for all future projects; each project gets its own detail document. The overarching contract is a(n):

- **A)** SLA
- **B)** SOW
- **C)** MSA
- **D)** NDA

<details><summary>Answer</summary>

**C) MSA** — Master service agreement.

</details>

### 296. `D5-057` · Obj 5.3 · Scenario

A document defines deliverables, timeline and price for a specific pentest engagement. This is a(n):

- **A)** MOU
- **B)** MSA
- **C)** SOW/work order
- **D)** BPA

<details><summary>Answer</summary>

**C) SOW/work order** — Statement of work covers a specific project.

</details>

### 297. `D5-058` · Obj 5.3 · Scenario

Two companies form a joint venture defining profit sharing and responsibilities. Agreement?

- **A)** SLA
- **B)** BPA
- **C)** NDA
- **D)** MOU

<details><summary>Answer</summary>

**B) BPA** — Business partners agreement.

</details>

### 298. `D5-059` · Obj 5.3 · Scenario

A contractor must not disclose the company's product roadmap. Agreement?

- **A)** BPA
- **B)** NDA
- **C)** SLA
- **D)** MOA

<details><summary>Answer</summary>

**B) NDA** — Non-disclosure agreement.

</details>

### 299. `D5-061` · Obj 5.3 · Scenario

Before signing, the company reviews the vendor's SOC 2 report, financials and breach history. This is:

- **A)** Attestation by the subject
- **B)** Legal hold
- **C)** Due diligence
- **D)** Rules of engagement

<details><summary>Answer</summary>

**C) Due diligence** — Due diligence evaluates vendors before selection.

</details>

### 300. `D5-062` · Obj 5.3 · Scenario

A procurement manager's spouse owns a bidding vendor. What issue must be addressed?

- **A)** Data sovereignty
- **B)** Right-to-audit
- **C)** Supply chain malware
- **D)** Conflict of interest

<details><summary>Answer</summary>

**D) Conflict of interest** — Conflicts of interest affect vendor selection.

</details>

### 301. `D5-063` · Obj 5.3 · Scenario

The company sends vendors a standardized set of security questions annually. This is a:

- **A)** Vendor questionnaire
- **B)** BIA
- **C)** Tabletop
- **D)** Penetration test

<details><summary>Answer</summary>

**A) Vendor questionnaire** — Questionnaires assess vendor posture.

</details>

### 302. `D5-064` · Obj 5.3 · Scenario

A pentest firm's contract specifies allowed IP ranges, testing hours and prohibited techniques. This is:

- **A)** Rules of engagement
- **B)** MOU
- **C)** SLA
- **D)** Right to audit

<details><summary>Answer</summary>

**A) Rules of engagement** — RoE defines scope and limits.

</details>

### 303. `D5-065` · Obj 5.3 · Scenario

The company analyzes where its network hardware components are manufactured and by whom. This is:

- **A)** Gap analysis
- **B)** BIA
- **C)** Root cause analysis
- **D)** Supply chain analysis

<details><summary>Answer</summary>

**D) Supply chain analysis** — Understanding supplier risk.

</details>

### 304. `D5-067` · Obj 5.3 · Scenario

A vendor provides an independent auditor's report instead of allowing on-site audits. This is an example of:

- **A)** Conflict of interest
- **B)** Independent assessment
- **C)** Rules of engagement
- **D)** Self-attestation only

<details><summary>Answer</summary>

**B) Independent assessment** — Third-party audits provide assurance.

</details>

### 305. `D5-068` · Obj 5.3 · Scenario

A vendor gets compromised and attackers use its VPN access to reach the company. Which TPRM area should have limited this?

- **A)** Vendor access controls and monitoring
- **B)** AUP
- **C)** Data retention
- **D)** Badge access

<details><summary>Answer</summary>

**A) Vendor access controls and monitoring** — Third-party access should be least privilege and monitored.

</details>

### 306. `D5-069` · Obj 5.4 · Scenario

A retailer stores and processes credit card transactions. Which standard applies?

- **A)** HIPAA
- **B)** FERPA
- **C)** PCI DSS
- **D)** SOX

<details><summary>Answer</summary>

**C) PCI DSS** — Cardholder data triggers PCI DSS.

</details>

### 307. `D5-070` · Obj 5.4 · Scenario

A US clinic handles patient health records. Regulation?

- **A)** GLBA
- **B)** FERPA
- **C)** PCI DSS
- **D)** HIPAA

<details><summary>Answer</summary>

**D) HIPAA** — Protected health information.

</details>

### 308. `D5-071` · Obj 5.4 · Scenario

A Montreal startup sells online to customers in France and Germany. Which regulation is most relevant to their customers' personal data?

- **A)** SOX
- **B)** FERPA
- **C)** HIPAA
- **D)** GDPR

<details><summary>Answer</summary>

**D) GDPR** — GDPR applies to processing EU residents' data regardless of company location.

</details>

### 309. `D5-072` · Obj 5.4 · Scenario

A US publicly traded company must ensure integrity of financial reporting controls. Law?

- **A)** SOX
- **B)** GDPR
- **C)** PCI DSS
- **D)** HIPAA

<details><summary>Answer</summary>

**A) SOX** — Sarbanes-Oxley.

</details>

### 310. `D5-073` · Obj 5.4 · Scenario

A US bank must protect customers' nonpublic financial information. Law?

- **A)** SOX
- **B)** FERPA
- **C)** HIPAA
- **D)** GLBA

<details><summary>Answer</summary>

**D) GLBA** — Gramm-Leach-Bliley.

</details>

### 311. `D5-074` · Obj 5.4 · Scenario

A US university must protect student grade records. Law?

- **A)** GLBA
- **B)** HIPAA
- **C)** PCI DSS
- **D)** FERPA

<details><summary>Answer</summary>

**D) FERPA** — Family Educational Rights and Privacy Act.

</details>

### 312. `D5-076` · Obj 5.4 · Scenario

A customer asks a company to delete all of their personal data. Which right is this?

- **A)** Right of first refusal
- **B)** Right to audit
- **C)** Due care
- **D)** Right to be forgotten (erasure)

<details><summary>Answer</summary>

**D) Right to be forgotten (erasure)** — GDPR erasure right.

</details>

### 313. `D5-079` · Obj 5.4 · Scenario

Employees sign an annual statement confirming they read and will follow security policies. This is:

- **A)** Rules of engagement
- **B)** Acknowledgement/attestation
- **C)** Risk transfer
- **D)** Legal hold

<details><summary>Answer</summary>

**B) Acknowledgement/attestation** — Formal acknowledgement supports compliance.

</details>

### 314. `D5-080` · Obj 5.4 · Scenario

Compliance status is reported to the board quarterly by the internal team. This is:

- **A)** Pentesting
- **B)** BIA
- **C)** Internal compliance reporting
- **D)** External reporting

<details><summary>Answer</summary>

**C) Internal compliance reporting** — Internal reports to leadership.

</details>

### 315. `D5-081` · Obj 5.4 · Scenario

A company must file a report with a regulator about its compliance status. Type?

- **A)** Tabletop
- **B)** Internal reporting
- **C)** Self-assessment only
- **D)** External compliance reporting

<details><summary>Answer</summary>

**D) External compliance reporting** — External = to regulators or outside parties.

</details>

### 316. `D5-084` · Obj 5.4 · Scenario

Compliance checks run automatically against cloud configurations and alert on drift. This is:

- **A)** Due diligence
- **B)** External audit
- **C)** Attestation
- **D)** Automated compliance monitoring

<details><summary>Answer</summary>

**D) Automated compliance monitoring** — Automation supports continuous compliance.

</details>

### 317. `D5-085` · Obj 5.4 · Scenario

After a breach, a company loses a major contract because it failed required security clauses. Consequence type?

- **A)** Sanction from a regulator
- **B)** Contractual impact
- **C)** Loss of license
- **D)** Criminal penalty

<details><summary>Answer</summary>

**B) Contractual impact** — Contracts can be terminated for non-compliance.

</details>

### 318. `D5-087` · Obj 5.5 · Scenario

A pentester is given network diagrams, source code and credentials. Test type?

- **A)** Physical test
- **B)** Partially known environment
- **C)** Unknown environment
- **D)** Known environment

<details><summary>Answer</summary>

**D) Known environment** — Formerly "white box".

</details>

### 319. `D5-088` · Obj 5.5 · Scenario

A pentester receives only the company name. Test type?

- **A)** Unknown environment
- **B)** Partially known
- **C)** Integrated
- **D)** Known environment

<details><summary>Answer</summary>

**A) Unknown environment** — Formerly "black box".

</details>

### 320. `D5-089` · Obj 5.5 · Scenario

A tester gets a list of IP ranges and a standard user account but no architecture docs. Type?

- **A)** Partially known environment
- **B)** Defensive
- **C)** Known environment
- **D)** Unknown environment

<details><summary>Answer</summary>

**A) Partially known environment** — Formerly "gray box".

</details>

### 321. `D5-090` · Obj 5.5 · Scenario

The tester searches LinkedIn, DNS records and job postings without touching company systems. This is:

- **A)** Passive reconnaissance
- **B)** Active reconnaissance
- **C)** Pivoting
- **D)** Exploitation

<details><summary>Answer</summary>

**A) Passive reconnaissance** — Passive recon avoids direct interaction.

</details>

### 322. `D5-091` · Obj 5.5 · Scenario

The tester runs Nmap against the company's public IPs. This is:

- **A)** Active reconnaissance
- **B)** OSINT only
- **C)** Social engineering
- **D)** Passive reconnaissance

<details><summary>Answer</summary>

**A) Active reconnaissance** — Active recon touches the target.

</details>

### 323. `D5-094` · Obj 5.5 · Scenario

A tester attempts to enter the building by posing as a delivery driver. Test type?

- **A)** Code review
- **B)** Physical penetration test
- **C)** Known environment network test
- **D)** Vulnerability scan

<details><summary>Answer</summary>

**B) Physical penetration test** — Physical pentests test facility controls.

</details>

### 324. `D5-095` · Obj 5.5 · Scenario

A regulator's examiners review a bank's controls. Assessment type?

- **A)** Red team
- **B)** External regulatory examination
- **C)** Internal self-assessment
- **D)** Tabletop

<details><summary>Answer</summary>

**B) External regulatory examination** — Regulators perform examinations.

</details>

### 325. `D5-096` · Obj 5.5 · Scenario

The internal audit committee reviews IT controls and reports to the board. This is:

- **A)** Bug bounty
- **B)** Regulatory examination
- **C)** Internal audit
- **D)** External audit

<details><summary>Answer</summary>

**C) Internal audit** — Internal audit is independent of operations but inside the org.

</details>

### 326. `D5-097` · Obj 5.5 · Scenario

A company hires an independent CPA firm to issue a SOC 2 Type II report. This is:

- **A)** Independent third-party audit
- **B)** Internal self-assessment
- **C)** Vendor questionnaire
- **D)** Penetration test

<details><summary>Answer</summary>

**A) Independent third-party audit** — External independent assurance.

</details>

### 327. `D5-099` · Obj 5.5 · Scenario

A department completes a checklist evaluating its own compliance before the external audit. This is:

- **A)** Red team test
- **B)** Independent audit
- **C)** Regulatory exam
- **D)** Self-assessment

<details><summary>Answer</summary>

**D) Self-assessment** — Internal self-assessments prepare for audits.

</details>

### 328. `D5-100` · Obj 5.5 · Scenario

During a pentest, the tester uses a compromised web server to reach internal hosts. This is:

- **A)** Pivoting/lateral movement
- **B)** Persistence only
- **C)** Passive recon
- **D)** Cleanup

<details><summary>Answer</summary>

**A) Pivoting/lateral movement** — Pivoting uses a foothold to go deeper.

</details>

### 329. `D5-101` · Obj 5.6 · Scenario

IT sends fake phishing emails and tracks who clicks, then provides targeted training. This is:

- **A)** Vishing attack
- **B)** Phishing simulation campaign
- **C)** Tabletop
- **D)** Penetration test of the firewall

<details><summary>Answer</summary>

**B) Phishing simulation campaign** — Simulations measure and improve awareness.

</details>

### 330. `D5-102` · Obj 5.6 · Scenario

An employee reports a suspicious email using the "Report Phish" button. What should happen next?

- **A)** Security analyzes it and responds, thanking the reporter
- **B)** Ignore it
- **C)** Discipline the employee
- **D)** Forward it to all staff

<details><summary>Answer</summary>

**A) Security analyzes it and responds, thanking the reporter** — Responding to reports reinforces the behavior.

</details>

### 331. `D5-103` · Obj 5.6 · Scenario

An employee notices a coworker copying large amounts of data to USB late at night and reports it. Training topic demonstrated?

- **A)** Password management
- **B)** Insider threat and anomalous behavior recognition
- **C)** Clean desk only
- **D)** Physical fire safety

<details><summary>Answer</summary>

**B) Insider threat and anomalous behavior recognition** — Recognizing risky behavior.

</details>

### 332. `D5-104` · Obj 5.6 · Scenario

Remote workers are trained to lock screens, avoid public Wi-Fi without VPN and secure home routers. Topic?

- **A)** Rules of engagement
- **B)** Hybrid/remote work security
- **C)** Data sovereignty
- **D)** Change management

<details><summary>Answer</summary>

**B) Hybrid/remote work security** — Remote work environment training.

</details>

### 333. `D5-106` · Obj 5.6 · Scenario

Employees are taught not to plug in unknown USB drives or charging cables. Topic?

- **A)** SSO usage
- **B)** Removable media and cables
- **C)** Password managers
- **D)** Encryption algorithms

<details><summary>Answer</summary>

**B) Removable media and cables** — Malicious media and O.MG-style cables.

</details>

### 334. `D5-107` · Obj 5.6 · Scenario

Staff are reminded not to discuss project details in public spaces or post badge photos online. Topic?

- **A)** Change management
- **B)** Operational security (OPSEC)
- **C)** Fail-open design
- **D)** Data retention

<details><summary>Answer</summary>

**B) Operational security (OPSEC)** — OPSEC limits information leakage.

</details>

### 335. `D5-109` · Obj 5.6 · Scenario

An employee accidentally emails a sensitive file to the wrong recipient. This is classified as:

- **A)** Unintentional risky behavior
- **B)** Hacktivism
- **C)** Nation-state attack
- **D)** Malicious insider

<details><summary>Answer</summary>

**A) Unintentional risky behavior** — Training addresses unintentional risks too.

</details>

### 336. `D5-110` · Obj 5.6 · Scenario

A security team designs content, schedules modules and assigns training by role. This is:

- **A)** Incident containment
- **B)** Development and execution of the awareness program
- **C)** Gap analysis
- **D)** Vendor monitoring

<details><summary>Answer</summary>

**B) Development and execution of the awareness program** — Program development then execution.

</details>

### 337. `D5-111` · Obj 5.6 · Scenario

Employees are taught to recognize urgency, authority and unusual payment requests in emails. Topic?

- **A)** Change approval
- **B)** Social engineering recognition
- **C)** Code signing
- **D)** Backup rotation

<details><summary>Answer</summary>

**B) Social engineering recognition** — Common SE indicators.

</details>

### 338. `D5-113` · Obj 5.6 · Scenario

Users are trained to use passphrases and a password manager rather than reuse passwords. Topic?

- **A)** Insider threat
- **B)** Removable media
- **C)** Password management
- **D)** OPSEC

<details><summary>Answer</summary>

**C) Password management** — Password hygiene.

</details>

### 339. `D5-114` · Obj 5.6 · Scenario

After a simulation, the 5% of employees who clicked twice receive additional focused training. This reflects:

- **A)** Reporting and targeted follow-up
- **B)** Risk avoidance
- **C)** Punitive termination policy
- **D)** Vendor management

<details><summary>Answer</summary>

**A) Reporting and targeted follow-up** — Use results to tailor training.

</details>

### 340. `D5-115` · Obj 5.2 · Scenario

A firm calculates that a breach would cost $2M, but the annual chance is 1%. ALE?

- **A)** $200,000
- **B)** $2,000,000
- **C)** $20,000
- **D)** $2,000

<details><summary>Answer</summary>

**C) $20,000** — 2,000,000 × 0.01.

</details>

### 341. `D5-116` · Obj 5.1 · Scenario

Which governance element would require that firewall changes follow CAB approval?

- **A)** NDA
- **B)** Information retention guideline
- **C)** Change management policy
- **D)** AUP

<details><summary>Answer</summary>

**C) Change management policy** — Policies set the requirement; procedures implement it.

</details>
