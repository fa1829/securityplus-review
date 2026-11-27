# Domain 4 — Security Operations (28%, the biggest domain)

[← Back to README](../README.md) · ⚠️ = historical weak spot

Domain 4 is the day-to-day work of a security team: hardening, asset handling, finding and fixing vulnerabilities, monitoring, identity management, automation, incident response and investigations. It's more than a quarter of the exam and heavily scenario-based.

---

<a id="obj-4-1"></a>
## 4.1 Given a scenario, apply common security techniques to computing resources

### Secure baselines
A **baseline** is the approved, hardened configuration for a type of system.
1. **Establish**: start from **CIS Benchmarks**, DISA **STIGs** or vendor guides, then adjust to your needs.
2. **Deploy**: push it with **Group Policy**, **MDM**, or configuration-management tools (Ansible, SCCM/Intune).
3. **Maintain**: monitor for **configuration drift**, update the baseline when new threats or versions appear, and re-apply it.

### Hardening targets
| Target | Typical hardening |
|---|---|
| **Mobile devices** | MDM, screen lock, encryption, remote wipe, app restrictions |
| **Workstations** | Patching, EDR, host firewall, no local admin, disable unused services |
| **Switches / routers** | Change defaults, disable unused ports, SSH not Telnet, SNMPv3, secure management VLAN, firmware updates |
| **Cloud infrastructure** | Least-privilege IAM, encryption by default, no public buckets, policy-as-code guard rails, logging on |
| **Servers** | Minimal installed roles, patching, secure configs, FIM, logging |
| **ICS/SCADA, embedded, RTOS, IoT** | Often can't be changed: **segment**, monitor, change default credentials, vendor-approved updates only |

### Wireless
- **Installation considerations**: a **site survey** measures signal and interference; a **heat map** visualizes coverage, helps place APs to avoid dead zones, and limits signal leaking outside the building.
- **Cryptographic protocols**:
  - **WPA2**: AES-CCMP; Personal mode uses a pre-shared key (PSK), whose captured handshake is vulnerable to **offline dictionary attacks**.
  - **WPA3**: **SAE** (Simultaneous Authentication of Equals) replaces the PSK handshake, which resists offline cracking and adds forward secrecy. Enterprise mode offers 192-bit security.
- **Authentication protocols**: **Personal** uses a shared passphrase. **Enterprise** uses **802.1X + RADIUS**, so each user has their own credentials (EAP-TLS, PEAP).
- **AAA / RADIUS** centralizes wireless authentication.

### Mobile solutions
- **MDM** (mobile device management): enforces policies, pushes apps, can remote-wipe, and **containerizes** corporate data.
- **Deployment models**:
  - **BYOD** (Bring Your Own Device): user-owned. Cheapest for the company, but the hardest to control and privacy-sensitive; use containerization and selective wipe.
  - **COPE** (Corporate-Owned, Personally Enabled): the company owns and controls the device and allows personal use.
  - **CYOD** (Choose Your Own Device): the user picks from an approved list and the company owns it.
- **Connection methods**: cellular, Wi-Fi and Bluetooth. Each one is an attack surface.

### Application security
- **Input validation**: check type, length, format and range **on the server side**. This stops injection and overflows.
- **Secure cookies**: `Secure` (HTTPS only), `HttpOnly` (JavaScript can't read it, which limits theft via XSS), `SameSite` (helps against CSRF).
- **Static code analysis (SAST)**: reviews source code **without running it**.
- **Code signing**: proves who the publisher is and that the code hasn't been changed.
- **Sandboxing**: runs code in an isolated environment to contain or observe it.
- **Monitoring**: application logs and runtime protection.

---

<a id="obj-4-2"></a>
## 4.2 Explain the security implications of proper hardware, software, and data asset management

You can't protect what you don't know you have. Asset management covers the **whole lifecycle**.

1. **Acquisition / procurement**: buy from trusted suppliers; check the vendor's security, support lifecycle and licensing.
2. **Assignment / accounting**: every asset has an **owner** (accountable) and a **classification** that drives how it's handled.
3. **Monitoring / asset tracking**: keep an **inventory** (CMDB, asset tags, agent-based discovery) and run **enumeration** to find unknown or rogue devices.
4. **Disposal / decommissioning**:
   - **Sanitization**: securely overwrite or wipe so the media can be **reused**.
   - **Destruction**: shredding, pulverizing, incineration. **Degaussing** erases magnetic media (HDD, tape) but **does nothing to SSDs** or flash, which need physical destruction or crypto-erase.
   - **Certification**: a **certificate of destruction** from the disposal vendor is proof for audits.
   - **Data retention**: keep data **as long as legally or business required, and no longer**. Over-retention increases breach impact.

---

<a id="obj-4-3"></a>
## 4.3 Explain various activities associated with vulnerability management ⚠️

The cycle runs **Identify → Analyze → Respond/Remediate → Validate → Report**, then repeats.

### Identification methods
- **Vulnerability scan**:
  - **Credentialed**: logs in, sees missing patches and configs accurately, **fewer false positives**.
  - **Non-credentialed**: sees only what's exposed, which is **the attacker's view**.
  - **Agent-based vs agentless**.
- **Application security testing**: **SAST** (source code), **DAST** (running app), **package / dependency monitoring** (software composition analysis: alerts on CVEs in libraries).
- **Threat feeds**: **OSINT** (public), **proprietary / third-party** (paid), **information-sharing organizations** (e.g., **ISACs** per industry), **dark web** monitoring.
- **Penetration testing**: **actively exploits** to prove real impact (scans only identify).
- **Responsible disclosure program / bug bounty**: outside researchers report flaws, sometimes for rewards.
- **System / process audit**.

### Analysis
- **Confirmation**:
  - **False positive**: reported, but **not actually there**. Wastes time and causes alert fatigue.
  - **False negative**: **really there but not reported**. **The dangerous one** ⚠️.
  - True positive / true negative: correct results.
- **Prioritization**: use **CVSS**, but adjust for context.
- **CVE**: the **identifier** for a known vulnerability (e.g., CVE-2021-44228 = Log4Shell).
- **CVSS**: the **severity score** from 0 to 10 (base, temporal and environmental metrics).
- **Vulnerability classification**, **exposure factor**, **environmental variables** (is it internet-facing? does it hold sensitive data?), **industry or organizational impact**, **risk tolerance**.

### Response and remediation
- **Patching**: the main fix.
- **Insurance**: transfers the financial impact.
- **Segmentation**: limits reachability.
- **Compensating controls**: e.g., block the vulnerable port or add IPS signatures when you can't patch yet.
- **Exceptions and exemptions**: formal, documented, management-approved risk acceptance **with an expiry date**.

### Validation
- **Rescanning** confirms the fix. Also **audit** and **verification**.

### Reporting
Metrics for management: open vulnerabilities by severity, time to remediate, SLA compliance.

---

<a id="obj-4-4"></a>
## 4.4 Explain security alerting and monitoring concepts and tools

### What to monitor
**Systems** (servers, endpoints), **applications**, and **infrastructure** (network devices, cloud).

### Activities
- **Log aggregation**: collect logs into one place.
- **Alerting**: rules or analytics produce alerts.
- **Scanning**: regular vulnerability and compliance scans.
- **Reporting**: dashboards and trend reports.
- **Archiving**: move older logs to cheaper storage to meet retention requirements.
- **Alert response and remediation/validation**: **quarantine**, **alert tuning** (cutting false positives so real alerts aren't buried).

### Tools
| Tool | What it does |
|---|---|
| **SIEM** | Collects and **correlates** logs from many sources, alerts, supports investigations and compliance reporting |
| **SCAP** | A set of standards for automating vulnerability and configuration checks (uses CVE, CVSS, CPE, XCCDF, OVAL) |
| **Benchmarks** | CIS/STIG configurations to compare systems against |
| **Agents vs agentless** | Agents give deeper visibility but must be installed and maintained; agentless is easier but shallower |
| **Antivirus** | Mostly signature-based; misses new or polymorphic malware |
| **DLP** | Detects and blocks sensitive data leaving (email, web, USB, cloud) |
| **SNMP traps** | Devices **push** alerts to a management station (SNMPv3 for security) |
| **NetFlow** | Flow **metadata** (who talked to whom, ports, bytes, time), **no payload**. Good for spotting exfiltration and beaconing |
| **Vulnerability scanners** | Nessus, Qualys, OpenVAS |

| Detection family | Scope |
|---|---|
| **EDR** | Endpoint telemetry, detection and response (isolate host, kill process, process tree) |
| **NDR** | Network traffic analytics |
| **XDR** | Correlates endpoint + network + cloud + email + identity |
| **SOAR** | Automates response playbooks across tools (see 4.7) |

**Time synchronization (NTP)** is essential: without consistent timestamps you can't correlate logs.

---

<a id="obj-4-5"></a>
## 4.5 Given a scenario, modify enterprise capabilities to enhance security

### Firewall
- **Rules** are processed **top-down and the first match wins**. Put specific rules above general ones. The last rule is **implicit deny**.
- **Access lists**, **ports/protocols**, **screened subnets**: open only what each host needs (e.g., TCP 443 to the web server, TCP 25 to the mail relay).

### IDS/IPS
- **Signature-based**: matches known patterns. Few false positives, but **misses zero-days**.
- **Anomaly / behavior-based**: compares against a baseline. Can catch new attacks but produces **more false positives**.
- **Trends**: watch for changes over time.

### Web filter
- **Agent-based**: enforces on the device, so it works **off-network** (remote workers).
- **Centralized proxy**: on-prem gateway.
- **URL scanning**, **content categorization** (gambling, malware), **block rules**, **reputation** scoring.

### Operating system security
- **Group Policy** (Windows domain settings).
- **SELinux** (Linux **mandatory access control**: label-based confinement of processes).

### Secure protocols and ports
Replace cleartext with encrypted protocols (Telnet → SSH, HTTP → HTTPS, LDAP → LDAPS, FTP → SFTP, SNMPv2c → SNMPv3). **Port selection** and **transport method** (TCP/UDP) matter too. See [`ports-protocols.md`](../cheatsheets/ports-protocols.md).

### DNS filtering
Blocks resolution of known-malicious or unwanted domains for all clients, early in the connection.

### Email security
| Control | What it does |
|---|---|
| **SPF** | DNS record listing which **servers/IPs may send** mail for the domain |
| **DKIM** | **Cryptographic signature** on the message; the receiver verifies it with the public key in DNS |
| **DMARC** | **Policy** for when SPF/DKIM fail (`none` / `quarantine` / `reject`) plus **reporting** to the domain owner |
| **Gateway** | Filters spam, malware, malicious links; sandboxes attachments |

### Other capabilities
- **File integrity monitoring (FIM)**: alerts when critical files change (hash comparison).
- **DLP**: as above.
- **NAC** ⚠️: checks device **identity and posture** (patches, AV) **before** it joins the network. Non-compliant devices go to a remediation or quarantine VLAN.
- **EDR/XDR**: as above.
- **User behavior analytics (UBA/UEBA)**: baselines normal user behavior and flags deviations (huge downloads, unusual hours).

---

<a id="obj-4-6"></a>
## 4.6 Given a scenario, implement and maintain identity and access management

### Account lifecycle
- **Provisioning / de-provisioning**: create accounts with the right access on day one and **remove access promptly** when someone leaves or changes role (to avoid orphaned accounts and privilege creep).
- **Permission assignments and implications**: groups and roles, not ad hoc individual grants.
- **Identity proofing**: verify a person's real identity before issuing credentials (ID check).
- **Attestation**: periodic **access reviews** where managers confirm their staff still need each permission.

### Federation and SSO
- **Single sign-on (SSO)**: authenticate once and get into many apps.
- **Federation**: trust **between organizations** or domains, so users sign in with their home identity (university credentials at a partner library).
- **LDAP**: protocol for querying directories (Active Directory). LDAPS adds encryption.
- **SAML**: **XML**-based assertions exchanged between an **Identity Provider (IdP)** and a **Service Provider (SP)**. Common for enterprise web SSO.
- **OAuth 2.0**: **authorization** framework: lets an app get a **token to access resources** on a user's behalf **without the user's password**.
- **OpenID Connect (OIDC)**: an **authentication** layer on top of OAuth (ID tokens, JSON/JWT). "Sign in with Google."
- **Interoperability**: standard protocols let different vendors' systems work together.

### Access control models
| Model | Who decides | Example |
|---|---|---|
| **Mandatory (MAC)** | The **system**, using labels (Top Secret) and user clearances; users can't change them | Military, SELinux |
| **Discretionary (DAC)** | The **owner** of the resource | File owner sets NTFS share permissions |
| **Role-based (RBAC)** | Permissions attached to **job roles** | All nurses get the nurse role |
| **Rule-based** | Admin-defined **rules** applied to everyone | Firewall ACLs, **time-of-day restrictions** |
| **Attribute-based (ABAC)** | Policies over **attributes** of the user, resource, action and environment | Dept=Finance AND managed device AND in Canada AND 9–5 |

**Least privilege**: the minimum access needed. Also: **separation of duties** (no single person completes a critical process alone) and **job rotation**.

### Multifactor authentication (MFA)
| Factor | Examples |
|---|---|
| **Something you know** | Password, PIN, security question |
| **Something you have** | Smart card, hardware token, authenticator app, **security key (FIDO2)** |
| **Something you are** | Fingerprint, face, retina, voice |
| **Somewhere you are** | GPS or IP geolocation, geofence |

- MFA requires **different factor types**. Password plus security question is still one factor.
- **Hard vs soft tokens**: a physical device vs an app. **SMS codes** are weakest (SIM swapping).
- **Biometrics**: **FAR** (false acceptance: a security risk) vs **FRR** (false rejection: a usability problem). **CER**, the crossover error rate where they're equal, measures accuracy (lower is better).
- **FIDO2 / passkeys**: public-key credentials bound to the site's origin, so they're **phishing-resistant** and passwordless.

### Password concepts
- **Length** matters more than complexity. Use passphrases and block known-breached passwords.
- Policies cover reuse, expiration and age. Modern guidance (NIST) avoids forced periodic changes unless a compromise is suspected.
- **Password managers** generate and store unique passwords. **Passwordless** options are FIDO2, biometrics and magic links.

### Privileged access management (PAM) ⚠️
PAM controls the **admin accounts that are already inside**:
- **Just-in-time (JIT) permissions**: elevated rights only for a time-limited window, then removed automatically.
- **Password vaulting**: privileged credentials are checked out from a vault and **rotated** after use.
- **Ephemeral credentials**: generated per session and then expire.
- Session recording and monitoring of admin activity.

*PAM vs NAC:* PAM governs **what privileged users do**. NAC governs **whether a device may join the network**.

**Kerberos** (AD authentication): a KDC issues tickets (TGT, then service tickets). It needs **time sync**, because clock skew breaks it. **RADIUS** vs **TACACS+**: see the [ports cheat sheet](../cheatsheets/ports-protocols.md).

---

<a id="obj-4-7"></a>
## 4.7 Explain the importance of automation and orchestration related to secure operations

**Automation** performs a single task without a person. **Orchestration** chains automated tasks across several systems into a workflow (SOAR playbooks).

### Use cases
User provisioning · resource provisioning · **guard rails** (blocking non-compliant actions, e.g., public storage buckets) · security groups · ticket creation · **escalation** (page the on-call engineer if an alert isn't acknowledged) · enabling/disabling services and access · **continuous integration and testing** (security tests on every commit) · integrations and **APIs**.

### Benefits
Efficiency and time saved · **enforces baselines** · standard infrastructure configurations · scaling securely · employee retention (less tedious work) · **faster reaction time** · **workforce multiplier** (a small team handles more).

### Other considerations (the real trade-offs)
- **Complexity**: harder to understand and troubleshoot.
- **Cost**: tooling and engineering time.
- **Single point of failure**: if the automation breaks or is compromised, everything it touches is affected.
- **Technical debt**: quick, unmaintained scripts become a burden.
- **Ongoing supportability**: someone has to own and update it.

---

<a id="obj-4-8"></a>
## 4.8 Explain appropriate incident response activities ⚠️

### Process (CompTIA's 7 steps)
1. **Preparation**: IR plan, playbooks, team roles, contact lists, tools, logging, training.
2. **Detection**: an alert, user report or threat-hunt finding shows a possible incident.
3. **Analysis**: confirm it's real, determine scope and severity (**triage**), decide who to notify.
4. **Containment**: **stop the spread** (isolate hosts, disable accounts, block IPs). Short-term first, then long-term.
5. **Eradication**: **remove the cause**: malware, attacker accounts, persistence, the exploited vulnerability.
6. **Recovery**: restore from clean backups, rebuild, return to production with **close monitoring**.
7. **Lessons learned**: a post-incident review of what happened and what to improve; update plans and controls.

*NIST SP 800-61 groups these into four phases:* Preparation · Detection & Analysis · Containment, Eradication & Recovery · Post-Incident Activity.

### Training and testing
- **Training**: everyone knows their role before an incident.
- **Tabletop exercise**: discussion-based walkthrough.
- **Simulation**: a hands-on, realistic exercise (red team vs blue team, live phishing).

### Root cause analysis and threat hunting
- **Root cause analysis (RCA)**: find the underlying cause (e.g., an unpatched VPN), not just the symptom, so it doesn't happen again.
- **Threat hunting**: **proactive** searching for undetected attackers, **assuming compromise**, often guided by threat intel (MITRE ATT&CK techniques).

### Digital forensics ⚠️
- **Legal hold**: a legal instruction to **preserve** relevant data and **suspend deletion** when litigation is expected.
- **Chain of custody**: a **documented record of every person who handled the evidence**, when and why. It proves the evidence wasn't tampered with; gaps can make it inadmissible.
- **Acquisition**: collecting evidence (disk images, memory dumps, logs) with forensically sound tools and **write blockers**.
- **Order of volatility** (collect the most volatile first):
  1. CPU registers and cache
  2. **RAM** (running processes, network connections, encryption keys)
  3. Swap/page file, temp files
  4. Disk
  5. Remote logs and monitoring data
  6. Physical configuration, network topology
  7. Archival media and backups
  
  *Practical point:* on a live box, **capture RAM before powering off**.
- **Hashing**: hash the original and the image (SHA-256). Matching hashes prove an exact copy. **Analyze the copy**, never the original.
- **Preservation**: keep evidence unaltered and secure (sealed bags, secured storage).
- **Reporting**: document findings, timeline, methods and conclusions.
- **E-discovery**: identifying, collecting and producing electronic records for legal proceedings.

---

<a id="obj-4-9"></a>
## 4.9 Given a scenario, use data sources to support an investigation

### Log data
| Log | What it tells you |
|---|---|
| **Firewall** | Allowed and denied connections, source/destination, ports |
| **Application** | What the app did with requests: errors, transactions, who did what |
| **Endpoint** | Processes, file changes, USB use, EDR detections |
| **OS-specific security** | Logins, privilege use, account changes (Windows Security log, Linux `auth.log`/`secure`) |
| **IDS/IPS** | Signature or anomaly hits, attack attempts |
| **Network** | Switch, router, DNS, DHCP, proxy, VPN logs |
| **Metadata** | Data about data: email headers (true sending servers), file timestamps and authors, photo EXIF location |

### Other data sources
- **Vulnerability scans**: show which weaknesses existed, explaining the likely entry point.
- **Automated reports**: reveal trends (e.g., rising failed VPN logins).
- **Dashboards**: real-time summaries for analysts and executives.
- **Packet captures (PCAP)**: **full content** of traffic. The most detailed evidence of exactly what was sent, but large to store.

### Picking the right source
| Question | Best source |
|---|---|
| Who logged in, and when? | OS security / authentication logs |
| What exactly did the malware send? | **Packet capture** |
| Which hosts talked, and how much data? | **NetFlow** / firewall logs |
| Where did this email really come from? | Email **headers** (metadata) |
| When was this file created or changed? | File **metadata** |
| Did the SQL injection succeed? | Web/application and database logs |
| Was the connection to the bad IP blocked? | **Firewall** logs |
| What did the process do on the host? | **Endpoint/EDR** logs |
| How was the attacker likely able to get in? | Vulnerability scan history |

Combining sources is powerful: a badge log showing the user in the office **plus** a VPN login from overseas at the same moment means **compromised credentials**.
