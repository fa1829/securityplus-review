# Domain 3 — Security Architecture (18%)

[← Back to README](../README.md)

Domain 3 is about *design*: where workloads run, how the network is laid out, how data is protected in each state, and how the business survives failures. Many questions describe an environment and ask which design choice fits best.

---

<a id="obj-3-1"></a>
## 3.1 Compare and contrast security implications of different architecture models

### Cloud and the shared responsibility matrix
The provider secures *of* the cloud; the customer secures what they put *in* it.

| Layer | On-prem | IaaS | PaaS | SaaS |
|---|---|---|---|---|
| Data, users, access, config | Customer | Customer | Customer | **Customer** |
| Application | Customer | Customer | Customer | Provider |
| Runtime / middleware | Customer | Customer | Provider | Provider |
| Operating system | Customer | **Customer** | Provider | Provider |
| Virtualization, hardware, facility | Customer | Provider | Provider | Provider |

**Key rule:** in every model the **customer is responsible for its data, identities and access configuration**. A SaaS breach caused by weak user passwords or MFA left off is the customer's fault.

### Cloud-era models
- **Hybrid cloud**: on-prem plus public cloud. Hard parts: consistent identity, policy and monitoring across both.
- **Third-party vendors**: you inherit their risk (see Domain 5.3).
- **Infrastructure as Code (IaC)**: infrastructure defined in templates (Terraform, CloudFormation). It's **repeatable and version-controlled**, and templates can be **scanned for misconfigurations before deployment**. The risk: one bad template spreads errors everywhere.
- **Serverless** (functions-as-a-service): no OS for you to patch. Security focuses on **function permissions, code, secrets and event inputs**.
- **Microservices**: an app split into small services talking over **APIs**. Easier to scale and isolate, but the **API attack surface grows**, so you need API gateways, authentication between services and rate limiting.

### Network infrastructure
- **Physical isolation / air gap**: no network connection at all. Used for very sensitive or OT systems. Still exposed to USB-borne malware.
- **Logical segmentation**: VLANs, subnets, firewalls.
- **Software-defined networking (SDN)**: separates the **control plane** (routing decisions, central controller) from the **data plane** (packet forwarding). Gives central, programmable policy, but the controller becomes a high-value target.

### Other architectures
- **On-premises**: full control and full responsibility. High capital cost.
- **Centralized vs decentralized**: centralized is easier to manage and monitor but is a **single point of failure**. Decentralized is more resilient but harder to keep consistent.
- **Containerization** (Docker, Kubernetes): lightweight and portable, but containers **share the host kernel**, so isolation is weaker than with VMs. Scan images, don't run as root, use minimal base images.
- **Virtualization**: risks include VM escape, **VM sprawl** (forgotten, unpatched VMs) and hypervisor flaws.
- **IoT**: often weak defaults, hard-coded credentials and no updates. Segment it.
- **ICS/SCADA** (industrial control systems): run physical processes, so **availability and safety come first**. Often legacy and unpatchable. Protect with segmentation, air gaps and strict monitoring.
- **RTOS** (real-time OS): guarantees timing (car brakes, medical pumps). Limited room for security software.
- **Embedded systems**: dedicated computers inside devices. Hard to patch and long-lived.
- **High availability**: designed for maximum uptime ("five nines" = 99.999% ≈ 5 minutes of downtime a year).

### Considerations to weigh
Availability · resilience · cost · responsiveness · scalability · ease of deployment · risk transference · ease of recovery · patch availability · **inability to patch** · power · compute.

---

<a id="obj-3-2"></a>
## 3.2 Given a scenario, apply security principles to secure enterprise infrastructure

### Infrastructure considerations
- **Device placement**: put controls where they see the traffic that matters (edge, between zones, in front of servers).
- **Security zones**: group assets by trust level: untrusted (internet), **screened subnet / DMZ** (public-facing servers), trusted internal, management, guest. Traffic between zones goes through firewalls.
- **Attack surface**: minimize exposed services and ports.
- **Connectivity**: how sites and users connect (VPN, SD-WAN, direct).
- **Failure modes**:
  - **Fail-open**: if the device fails, traffic **passes**. Preserves availability (hospital, safety systems).
  - **Fail-closed**: if the device fails, traffic is **blocked**. Preserves security (bank, classified network).
- **Device attributes**:
  - **Active vs passive**: an active device can take action (IPS blocks); a passive one only observes (IDS alerts).
  - **Inline vs tap/monitor**: inline devices sit in the traffic path and can block, but add latency and are a point of failure. Tap/SPAN devices get a **copy** of traffic.

### Network appliances
| Appliance | Purpose |
|---|---|
| **Jump server / bastion host** | A hardened, monitored single entry point for admins into a secure zone |
| **Forward proxy** | Acts for **internal clients** going out: filtering, caching, logging |
| **Reverse proxy** | Sits in front of **servers**: hides them, terminates TLS, load-balances, caches |
| **IDS / IPS** | Detect only / detect and block intrusions |
| **Load balancer** | Spreads traffic across servers for availability and scale; can also offload TLS |
| **Sensors** | Collect traffic or telemetry for IDS, NDR, SIEM |

### Port security
- **802.1X** port-based network access control has three roles: **supplicant** (client device) → **authenticator** (switch or AP) → **authentication server** (RADIUS). The port stays closed until the device authenticates.
- **EAP** (Extensible Authentication Protocol) is the framework that carries the authentication method (EAP-TLS with certificates is the strongest; PEAP uses passwords inside a TLS tunnel).

### Firewall types
| Type | Operates at | Best for |
|---|---|---|
| **Packet filter / stateful (Layer 4)** | IPs, ports, connection state | Basic network segmentation |
| **NGFW (Layer 7)** | Application-aware: identifies apps whatever the port; IPS, user identity, TLS inspection | Enterprise perimeter and internal zones |
| **WAF** | HTTP/HTTPS only; inspects web requests | Protecting web apps from **SQLi, XSS**, and similar |
| **UTM** | All-in-one: firewall, IPS, AV, content filter, VPN | Small and branch offices; simple, but one box doing everything can bottleneck |

### Secure communication and access
- **VPN**: **site-to-site** (connects networks, always on) vs **remote access** (individual users; SSL/TLS or IPsec clients). **Full tunnel** sends all traffic through the VPN; **split tunnel** sends only corporate traffic.
- **IPsec**:
  - **AH** (Authentication Header): integrity and authentication, **no encryption**.
  - **ESP** (Encapsulating Security Payload): **encryption** plus integrity.
  - **Transport mode**: protects the payload only (host-to-host). **Tunnel mode**: encrypts the **whole original packet** and adds a new header (site-to-site gateways).
  - **IKE** negotiates keys (UDP 500).
- **TLS**: secures application traffic (HTTPS, LDAPS, SMTPS). Use TLS 1.2 or 1.3.
- **SD-WAN**: software-defined WAN that intelligently routes branch traffic over several links (broadband, LTE, MPLS).
- **SASE** (Secure Access Service Edge): cloud-delivered **networking plus security**, combining SD-WAN with SWG, CASB, ZTNA and FWaaS. Suits distributed and remote workforces.
- **ZTNA**: per-application access based on identity and device posture, instead of putting the user on the whole network.

### Selecting controls
Weigh **cost**, **compliance requirements**, **ease of management**, staff skills and how well the control fits the risk.

---

<a id="obj-3-3"></a>
## 3.3 Compare and contrast concepts and strategies to protect data

### Data types
**Regulated** (PII, PHI, cardholder data) · **trade secret** · **intellectual property** · **legal information** · **financial information** · **human-readable** vs **non-human-readable** (binary, encoded, encrypted).

### Data classifications
Typical commercial labels, from least to most sensitive: **public → private/internal → sensitive → confidential → restricted/critical**. Government uses: unclassified → confidential → secret → top secret. Classification decides the handling rules (encryption, who can access, how to destroy).

### Data states
| State | Meaning | Protection |
|---|---|---|
| **At rest** | Stored on disk, in a DB, in backups | FDE, database/TDE encryption, file encryption, permissions |
| **In transit / in motion** | Moving across a network | TLS, IPsec, VPN, SSH |
| **In use** | Being processed in memory or CPU | Secure enclaves / confidential computing, memory protection, access controls |

### Location concerns
- **Data sovereignty**: data is subject to the **laws of the country where it's stored** (and sometimes where the data subject lives). This affects cloud region choices.
- **Geolocation**: rules based on the user's or data's location (e.g., block access from certain countries, keep data in-region).

### Methods to secure data
| Method | How it works | When to choose it |
|---|---|---|
| **Geographic restrictions** | Limit access or storage by location | Sovereignty, licensing |
| **Encryption** | Reversible with the key | Confidentiality at rest and in transit |
| **Hashing** | One-way fingerprint | Integrity checks, password storage |
| **Masking** | Hides part of the data or replaces it with realistic fakes | Display screens, test and dev data |
| **Tokenization** | Swaps data for a random token; a vault maps it back | Payments, reducing PCI scope |
| **Obfuscation** | Makes data or code hard to understand | Code protection |
| **Segmentation** | Keeps sensitive data in isolated zones | Database tiers, PCI cardholder environment |
| **Permission restrictions** | ACLs, least privilege | Every case |
| **Data minimization** | Collect and keep only what you need | Privacy regulations |

---

<a id="obj-3-4"></a>
## 3.4 Explain the importance of resilience and recovery in security architecture

### High availability
- **Load balancing (active/active)**: all nodes serve traffic, and losing one only reduces capacity.
- **Clustering / failover (active/passive)**: a standby node takes over when the primary fails.

### Site considerations
| Site | What's there | Ready in | Cost |
|---|---|---|---|
| **Hot** | Fully equipped, live or near-live data, staff can move in | Minutes to hours | $$$ |
| **Warm** | Hardware and connectivity installed; data restored from backups | Hours to days | $$ |
| **Cold** | Space, power and cooling only | Days to weeks | $ |
| Mobile | Trailer or container site | Varies | Varies |

**Geographic dispersion**: sites far enough apart that one regional disaster (flood, outage) can't hit both.

### Platform diversity and multi-cloud
- **Platform diversity**: different vendors or OSs (e.g., two firewall brands in layers), so a single vulnerability doesn't take everything down.
- **Multi-cloud**: more than one cloud provider, so one provider's outage or lock-in doesn't stop the business. Costs more and adds complexity.

### Continuity
- **Continuity of operations (COOP)**: keeps essential functions running during a disruption (people, facilities, processes, not just IT).
- **Capacity planning**: enough **people**, **technology** and **infrastructure** for normal peaks and for crisis operation.

### Testing (plans that aren't tested will fail)
| Test | What happens |
|---|---|
| **Tabletop exercise** | Discussion-based walkthrough of a scenario with key people. Cheap, finds gaps in roles and communication |
| **Simulation** | A realistic scenario acted out (often without touching production) |
| **Failover** | Actually switching to backup systems or the site |
| **Parallel processing** | The backup system runs **alongside** production to confirm it gives the same results |

### Backups
- **Onsite vs offsite**: onsite restores fast; offsite survives site disasters. Follow the **3-2-1 rule**: 3 copies, 2 media types, 1 offsite (and ideally one offline or immutable copy against ransomware).
- **Frequency** sets your achievable **RPO**.
- **Encryption** of backups (a lost tape is a breach otherwise).
- **Snapshots**: point-in-time images of a VM or volume for fast rollback.
- **Recovery**: test your restores. A backup you can't restore is worthless.
- **Replication**: near-real-time copying to another system or site. Gives a low RPO, but **also copies corruption and ransomware**, so it is **not a backup by itself**.
- **Journaling**: logs changes or transactions so a system can be restored to a consistent point.

| Backup type | Backs up | Backup speed | Restore needs |
|---|---|---|---|
| **Full** | Everything | Slowest | The full backup only |
| **Incremental** | Changes since the **last backup of any type** | Fastest | Last full **plus every** incremental since |
| **Differential** | Changes since the **last full** | Medium (grows each day) | Last full **plus the latest** differential |

### Power
- **UPS**: batteries for seconds to minutes. Bridges short outages and allows a clean shutdown or the generator start.
- **Generator**: long-term power for hours or days.
- Also: dual power supplies, separate power feeds, PDUs.

### Quick traps
- SaaS breach from weak user passwords → **customer** responsibility.
- Hospital appliance must keep traffic flowing on failure → **fail-open**.
- Protect a web app from SQLi/XSS → **WAF**.
- Replication alone is **not** a backup.
- Restore = full + *all* incrementals vs full + *latest* differential.
- Remote users, cloud-delivered security, many branches → **SASE**.
