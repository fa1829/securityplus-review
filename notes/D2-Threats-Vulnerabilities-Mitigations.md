# Domain 2 — Threats, Vulnerabilities, and Mitigations (22%)

[← Back to README](../README.md) · ⚠️ = historical weak spot

Domain 2 covers *who* attacks, *how they get in*, *what weakness they use*, *what it looks like in the logs*, and *how to reduce it*. Most questions here are scenarios: you read the indicators and name the attack or actor.

---

<a id="obj-2-1"></a>
## 2.1 Compare and contrast common threat actors and motivations ⚠️

### Actors

| Actor | Resources and skill | Typical motivation | Scenario clues |
|---|---|---|---|
| **Nation-state** | Very high funding, custom malware, zero-days; runs **APTs** (advanced persistent threats) that stay hidden for months | Espionage, war, disrupting critical infrastructure, political influence | Long dwell time, defense or government targets, very stealthy |
| **Organized crime** | High; professional "business" with affiliates and help desks (ransomware-as-a-service) | **Money**: ransomware, fraud, data sale, extortion | Ransom demands, crypto payments, BEC |
| **Hacktivist** | Low to medium | **Ideology or philosophy**: protest, exposing wrongdoing | Defacement with slogans, DDoS against a cause, leaks |
| **Insider threat** | Already has **legitimate access**, knows the systems | Revenge, money, coercion, or simple **carelessness** (unintentional) | Disgruntled or fired employee, contractor misusing access |
| **Unskilled attacker** (script kiddie) | Low; uses tools and exploits others wrote | Thrill, notoriety, curiosity | Off-the-shelf DDoS tools, bragging |
| **Shadow IT** | Internal, well-meaning staff | Convenience, getting work done faster | Unapproved SaaS, personal cloud storage, rogue Wi-Fi APs |

### Attributes the exam asks you to compare
- **Internal vs external**: inside or outside the organization.
- **Resources and funding**: who can afford zero-days and long campaigns.
- **Level of sophistication and capability**.

### Motivations (official list)
Data exfiltration · espionage · service disruption · blackmail · financial gain · philosophical/political beliefs · ethical · revenge · disruption/chaos · war.

*Tip:* if the scenario shows **no money demand and a public message**, think hacktivist. **Money**, think organized crime. **Stealth over years**, think nation-state.

---

<a id="obj-2-2"></a>
## 2.2 Explain common threat vectors and attack surfaces

The **threat vector** is the path an attacker uses to get in. The **attack surface** is the total of all possible entry points. Reducing the attack surface means fewer paths.

### Technical vectors
- **Message-based**: email (phishing, malicious attachments), SMS (**smishing**), instant messaging.
- **Image-based**: malicious code or links hidden in images (e.g., QR-code phishing, sometimes called "quishing").
- **File-based**: weaponized Office macros, PDFs, archives, scripts.
- **Voice call**: **vishing**, VoIP spoofing.
- **Removable device**: USB drops (baiting), malicious charging cables.
- **Vulnerable software**: **client-based** (an installed agent or app that has flaws) vs **agentless** (nothing installed, but the exposed service can still be attacked).
- **Unsupported systems and apps**: end-of-life software gets no patches.
- **Unsecure networks**: wireless (open or WEP, evil twin), wired (open switch ports), **Bluetooth** (bluejacking = sending unsolicited messages; **bluesnarfing** = stealing data).
- **Open service ports**: every listening service is a possible entry point.
- **Default credentials**: `admin/admin` on cameras, routers, IoT.
- **Supply chain**: **managed service providers (MSPs)**, vendors and suppliers. Compromising one supplier reaches all its customers (SolarWinds-style).

### Human vectors / social engineering ⚠️
Social engineering works on human reactions: **authority, urgency, scarcity, familiarity, trust, intimidation, social proof**.

| Term | Meaning |
|---|---|
| **Phishing** | Mass deceptive messages |
| **Spear phishing** | Targeted at a specific person or group, using researched details |
| **Whaling** | Spear phishing aimed at executives |
| **Vishing / smishing** | Voice / SMS: these name the **channel** |
| **Pretexting** | An invented scenario or identity that justifies the request ("I'm from IT, your account is locked"): this names the **technique** |
| **Impersonation** | Pretending to be a specific person or role |
| **Business email compromise (BEC)** | A compromised or spoofed executive or vendor email used to redirect payments or wire transfers |
| **Watering hole** | Infecting a website the target group often visits |
| **Typosquatting** | Registering misspelled domains (`micros0ft.com`) |
| **Brand impersonation** | Copying a company's logo and look to deceive |
| **Misinformation / disinformation** | False information: accidental / deliberate |
| **Pharming** | Redirecting users to a fake site through DNS or hosts-file poisoning, even when they type the correct URL |

---

<a id="obj-2-3"></a>
## 2.3 Explain various types of vulnerabilities

A **vulnerability** is a weakness. A **threat** is what could exploit it. An **exploit** is the actual method.

### Application
- **Memory injection**: putting code into another process's memory (e.g., DLL injection) to run with its privileges.
- **Buffer overflow** ⚠️: a program writes more data than a buffer holds and overwrites nearby memory. In a **stack-based** overflow this can overwrite the function's **return address** and redirect execution to attacker code. Defenses: bounds checking, safe languages, ASLR, DEP/NX, stack canaries.
  - Not the same as an **integer overflow**, where arithmetic goes past a variable's maximum and **wraps around** (e.g., to a negative number), often defeating size checks.
- **Race condition / TOC-TOU** (time-of-check to time-of-use): the state changes between when it's checked and when it's used (e.g., a double withdrawal).
- **Malicious update**: an attacker abuses the update channel to deliver malware.

### Operating system and web
- **OS-based**: unpatched kernels, privilege escalation flaws, weak defaults.
- **SQL injection (SQLi)**: user input becomes part of a DB query (`' OR 1=1--`). Fix with **parameterized queries / prepared statements**, input validation and least-privilege DB accounts.
- **Cross-site scripting (XSS)** ⚠️: an attacker's script runs in *other users'* browsers through a trusted site.
  - **Stored (persistent)**: saved on the server (forum post, comment) and **runs for every visitor**. The most dangerous kind.
  - **Reflected**: sent in a crafted link or request and **echoed back** in the response; it only affects whoever clicks.
  - **DOM-based**: the client-side JavaScript itself handles input unsafely.
  - Fixes: output encoding, input validation, Content Security Policy, HttpOnly cookies.

### Hardware, virtualization, cloud
- **Firmware**: flaws in BIOS/UEFI or device firmware. Malware there can survive OS reinstalls.
- **End-of-life (EOL)** / **legacy**: no vendor patches.
- **Virtualization**: **VM escape** (breaking out of a guest to the hypervisor or other VMs), **resource reuse** (leftover data in reassigned memory or disk).
- **Cloud-specific**: misconfigured storage, overly permissive IAM, insecure APIs, unmanaged keys.

### Supply chain, crypto, configuration, mobile
- **Supply chain**: service providers, hardware providers (tampered chips), software providers and **open-source libraries**.
- **Cryptographic**: weak or deprecated algorithms (MD5, SHA-1, RC4, TLS 1.0), poor key management, weak random numbers.
- **Misconfiguration**: public buckets, default settings, unnecessary services, open admin panels. Among the most common real-world causes of breaches.
- **Mobile device**: **side loading** (installing apps from outside the official store), **jailbreaking** (iOS) and **rooting** (Android), which remove the OS's built-in protections.
- **Zero-day**: unknown to the vendor or with no patch yet. Signature tools miss it, so behavior-based detection and defense in depth matter.

---

<a id="obj-2-4"></a>
## 2.4 Given a scenario, analyze indicators of malicious activity

### Malware ⚠️

| Type | How it works | Tell-tale indicator |
|---|---|---|
| **Ransomware** | Encrypts files (and often steals them first, "double extortion") and demands payment | Renamed or encrypted files, ransom note |
| **Trojan** | Looks legitimate but carries a hidden payload | "Free tool" that does extra things |
| **RAT** (remote access Trojan) | A Trojan that gives the attacker remote control | Backdoor, outbound C2 connections |
| **Worm** | **Spreads itself** across networks with **no user action** | Fast spread between hosts, scanning traffic |
| **Virus** | Attaches to a host file and needs a user to run it | Infected executables or documents |
| **Spyware** | Secretly collects activity and data | Data sent out, browser changes |
| **Keylogger** | Records keystrokes | Credential theft |
| **Bloatware** | Unwanted pre-installed apps that use resources and add attack surface | New devices |
| **Logic bomb** | Code that triggers on a date or event (often planted by an insider) | "If my account is disabled, delete DB" |
| **Rootkit** | Hides in the kernel or boot process and makes the OS lie about what's running | AV and Task Manager show nothing; only external evidence (network, offline scan) |
| **Fileless** | Runs in memory and uses built-in tools (PowerShell, WMI, "living off the land") | Little or nothing on disk; suspicious script activity |

### Physical attacks
- **Brute force** (forcing doors or locks), **RFID cloning** (copying badges), **environmental** (tampering with HVAC, power, fire suppression).

### Network attacks
- **DDoS**: many sources flood a target. **Amplified/reflected** DDoS sends small spoofed requests (DNS, NTP) that trigger large responses aimed at the victim.
- **DNS attacks**: cache poisoning (wrong IP returned), DNS tunneling (data hidden in DNS queries), domain hijacking.
- **Wireless**: **evil twin** (fake AP with the same SSID), **rogue AP** (unauthorized AP on the network), **deauthentication** (forces clients off so they reconnect), jamming.
- **On-path (MITM)**: the attacker sits between two parties to read or change traffic (via ARP poisoning, evil twin, etc.).
- **Credential replay**: reusing captured credentials or tokens. **Pass-the-hash** reuses an NTLM hash without cracking it.
- **Malicious code**: scripts, macros, exploits delivered over the network.

### Application attacks
- **Injection** (SQL, command, LDAP, XML/XXE), **buffer overflow**, **replay**, **privilege escalation** (vertical = higher rights; horizontal = another user's rights).
- **Forgery**:
  - **CSRF** (cross-site request forgery): tricks the **victim's browser** into sending an authenticated request ("transfer money") to a site where they're logged in.
  - **SSRF** (server-side request forgery): tricks the **server** into making requests for the attacker, often to internal services or cloud metadata (`169.254.169.254`).
- **Directory traversal**: `../../etc/passwd` reaches files outside the web root.

### Cryptographic attacks
- **Downgrade**: forces older, weaker protocol versions (e.g., TLS 1.0, SSL).
- **Collision**: two inputs give the same hash. The **birthday attack** uses the probability of finding one.

### Password attacks
- **Spraying**: **one common password against many accounts**, which avoids lockouts.
- **Brute force**: many passwords against one account (online) or a stolen hash (offline).
- **Dictionary**: tries words from a list. **Credential stuffing**: tries username/password pairs leaked from other sites. **Rainbow table**: looks up precomputed hashes (defeated by salting).

### Indicators of compromise (IoCs)
| Indicator | What it suggests |
|---|---|
| **Account lockout** | Brute-force attempts |
| **Concurrent session usage** | One account in use from two places at once: stolen credentials |
| **Blocked content** | Security tools stopping malicious downloads or sites |
| **Impossible travel** | Logins from distant places within minutes |
| **Resource consumption** | CPU, disk or bandwidth spikes (cryptominer, exfiltration, DDoS) |
| **Resource inaccessibility** | Services or files suddenly unavailable (ransomware, DoS) |
| **Out-of-cycle logging** | Activity at unusual times, or log entries out of sequence |
| **Published/documented** | Your data shows up on a leak site or dark web forum |
| **Missing logs** | Gaps where the attacker cleared logs |

---

<a id="obj-2-5"></a>
## 2.5 Explain the purpose of mitigation techniques used to secure the enterprise

| Technique | What it does | Example |
|---|---|---|
| **Segmentation** | Splits the network into zones so a breach can't spread freely | VLANs, firewalls between departments, separate OT network |
| **Access control** | Restricts who can reach what (**ACLs**, file **permissions**) | Only HR can read the salary share |
| **Application allow list** | Only approved software can run; everything else is blocked | Kiosks, servers, high-security workstations |
| **Isolation** | Cuts a compromised or high-risk system off while keeping it powered on for evidence | Quarantine VLAN, EDR "isolate host" |
| **Patching** | Removes known vulnerabilities | Monthly OS and app updates |
| **Encryption** | Makes stolen data unreadable | FDE on laptops, TLS |
| **Monitoring** | Detects attacks early | SIEM, EDR, NetFlow |
| **Least privilege** | Users and services get the minimum rights they need | No local admin for standard users |
| **Configuration enforcement** | Automatically keeps systems at the approved baseline | GPO, MDM, config-management tools that reverse drift |
| **Decommissioning** | Retires assets safely: wipes data, removes DNS and accounts | Prevents forgotten "zombie" servers |
| **Hardening** | Reduces the attack surface of each system | See below |

**Hardening techniques:** install **EDR**, enable a **host-based firewall** and **HIPS**, **disable unused ports and protocols**, **change default passwords**, **remove unnecessary software and services**, apply secure baselines.

### Quick traps
- Many accounts, one password, one IP → **password spraying**.
- Logins from Montreal and Lagos 10 minutes apart → **impossible travel**.
- Script saved in comments runs for every visitor → **stored XSS**.
- Spreads with no clicks → **worm**.
- Marketing using unapproved Dropbox → **shadow IT**.
- Can't patch → **segment/isolate** (compensating control).
- Nothing on disk, PowerShell in memory → **fileless**.
