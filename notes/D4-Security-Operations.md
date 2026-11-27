# Domain 4 — Security Operations (28% — biggest domain)

> ⚠️ = historical weak spot.

---

## 4.1 Security techniques for computing resources (scenario)

- **Secure baselines**: establish → deploy (GPO, MDM, config mgmt) → maintain (CIS Benchmarks, STIGs).
- **Hardening targets**: mobile, workstations, switches, routers, cloud infra, servers, ICS/SCADA, embedded, RTOS, IoT.
- **Wireless**: site survey, **heat map**; **WPA3** (SAE replaces PSK handshake; resists offline dictionary attacks); **WPA2/3-Enterprise** = 802.1X + RADIUS; AAA.
- **Mobile**: **MDM**; deployment models **BYOD** (user-owned), **COPE** (corporate-owned, personally enabled), **CYOD** (choose from approved list). Connection methods: cellular, Wi-Fi, Bluetooth.
- **Application security**: input validation, secure cookies, **static code analysis (SAST)**, **code signing**, **sandboxing**, monitoring.

---

## 4.2 Hardware, software, data asset management

Acquisition/procurement → assignment/accounting (**ownership**, classification) → monitoring/**asset tracking** (inventory, enumeration) → **disposal/decommissioning**:
- **Sanitization** (overwrite/wipe for reuse), **destruction** (shred, pulverize, degauss — HDD only; degaussing does nothing to SSD), **certificate of destruction** (from vendor), **data retention** (keep per legal requirement).

---

## 4.3 Vulnerability management ⚠️

- **Identification**: vulnerability scan (credentialed = deeper, fewer FP; non-credentialed = attacker's view), application security (SAST/DAST, package monitoring), threat feeds (OSINT, proprietary, ISACs, dark web), **penetration testing**, **responsible disclosure / bug bounty**, system/process audit.
- **Analysis**: confirm (**false positive** = reported but not real; **false negative** = real but not reported — the dangerous one ⚠️), prioritize, **CVSS** (severity score 0–10), **CVE** (identifier), classification, exposure factor, environmental variables, impact, risk tolerance.
- **Response/remediation**: patching, insurance, segmentation, **compensating controls**, **exceptions/exemptions**.
- **Validation**: **rescanning**, audit, verification. **Reporting**.

---

## 4.4 Alerting and monitoring concepts & tools

- Monitor: systems, applications, infrastructure.
- Activities: log **aggregation**, **alerting**, **scanning**, reporting, **archiving**, alert response (quarantine, **alert tuning** — reduce false positives).
- **Tools**: **SCAP** (standard for automated compliance/vuln checks), **benchmarks**, agents vs agentless, **SIEM** (collect + correlate + alert), antivirus, **DLP**, **SNMP traps**, **NetFlow** (traffic metadata — who talked to whom, how much), vulnerability scanners.

| Tool | Scope |
|---|---|
| EDR | Endpoint detect + respond |
| XDR | EDR + network + cloud + email correlated |
| NDR | Network traffic analytics |
| SIEM | Central logs + correlation |
| SOAR | Automated playbook response |

---

## 4.5 Modify enterprise capabilities (scenario)

- **Firewall**: rules (implicit deny last), ACLs, ports/protocols, **screened subnets**.
- **IDS/IPS**: trends, **signatures** (known attacks) vs **anomaly/behavior-based** (zero-day capable, more FP).
- **Web filter**: agent-based, centralized proxy, **URL scanning**, content categorization, block rules, reputation.
- **OS security**: **Group Policy**, **SELinux** (mandatory access control on Linux).
- **Secure protocols** + **port selection** (see `cheatsheets/ports-protocols.md`), transport method.
- **DNS filtering**.
- **Email security**: **SPF** (which IPs may send for domain), **DKIM** (cryptographic signature of message), **DMARC** (policy: what to do if SPF/DKIM fail + reporting), gateway.
- **File integrity monitoring (FIM)**, **DLP**, **NAC** ⚠️ (posture check before network admission), **EDR/XDR**, **user behavior analytics (UBA/UEBA)**.

---

## 4.6 Identity and access management (scenario)

- **Provisioning/de-provisioning**, permission assignments, identity proofing, **federation** (trust between orgs), **SSO**:
  - **LDAP** (directory), **OAuth** (*authorization* — delegated access tokens), **SAML** (XML assertions; enterprise web SSO; IdP ↔ SP), **OpenID Connect** (authentication layer on OAuth).
- **Interoperability**, **attestation** (periodic access review by managers).
- **Access control models**

| Model | Who decides | Hook |
|---|---|---|
| MAC | System via labels/clearances | Military, "Top Secret" |
| DAC | Owner of the resource | NTFS share by owner |
| RBAC | Job role | "Nurse role" |
| Rule-based | Admin rules | Firewall rule, time-of-day |
| ABAC | Attributes (user, resource, environment) | "Dept=HR AND location=Canada AND 9-5" |

- Time-of-day restrictions, **least privilege**.
- **MFA** — factors: know / have / are / somewhere you are. Two of the *same* factor ≠ MFA. Hard vs soft tokens; security keys (FIDO2); biometrics (FAR/FRR, **CER** = crossover, lower is better).
- **Password concepts**: length > complexity, reuse, expiration, age; **password managers**; **passwordless**.
- **PAM** ⚠️: **just-in-time permissions**, **password vaulting**, **ephemeral credentials**, session recording. *PAM = controls admins already inside. NAC = controls devices getting onto the network.*

---

## 4.7 Automation and orchestration

- Use cases: user provisioning, resource provisioning, **guard rails**, security groups, ticket creation, escalation, enabling/disabling services, CI testing, integrations/APIs.
- Benefits: efficiency, enforcing baselines, standard configs, scaling securely, employee retention, **reaction time**, workforce multiplier.
- Considerations: **complexity**, cost, **single point of failure**, **technical debt**, ongoing supportability.

---

## 4.8 Incident response activities ⚠️

**Process (CompTIA order)**: **Preparation → Detection → Analysis → Containment → Eradication → Recovery → Lessons learned**
(NIST compresses this into 4: Preparation · Detection & Analysis · Containment, Eradication & Recovery · Post-incident activity.)

- **Training**, **testing**: tabletop exercise (discussion), simulation (hands-on).
- **Root cause analysis**, **threat hunting** (proactive — assume compromise).
- **Digital forensics** ⚠️:
  - **Legal hold** (preserve, don't delete — triggered by litigation).
  - **Chain of custody** (who handled evidence, when — proves integrity in court).
  - **Acquisition**, **reporting**, **preservation**, **e-discovery**.
  - **Order of volatility** (most → least): CPU registers/cache → **RAM** → swap/temp → disk → remote logs → archival/backups.
  - Hash evidence (SHA-256) before and after imaging; work on the **copy**.

---

## 4.9 Use data sources to support an investigation (scenario)

- **Log data**: firewall, application, endpoint, OS-specific security, IPS/IDS, network, metadata.
- **Data sources**: vulnerability scans, automated reports, dashboards, **packet captures** (full content — the deepest evidence).

| Question | Best source |
|---|---|
| Who logged in and when? | OS security logs / authentication logs |
| What did the malware send over the wire? | Packet capture |
| Which hosts talked, how much? | NetFlow / firewall logs |
| What did the email header say? | Email metadata |
| When was this file created? | File metadata |
