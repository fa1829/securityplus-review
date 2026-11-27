# Domain 3 — Security Architecture

90 questions (48 scenario, 42 concept). Answers are collapsed — click **Answer** to reveal.

### 1. `D3-001` · Obj 3.1 · Scenario

A company uses a SaaS CRM and a breach occurs because a salesperson reused a weak password. Who is responsible for preventing this?

- **A)** The cloud hosting data center
- **B)** The SaaS provider
- **C)** The ISP
- **D)** The customer

<details><summary>Answer</summary>

**D) The customer** — In SaaS the customer still owns user access and data.

</details>

### 2. `D3-002` · Obj 3.1 · MCQ

In IaaS, who is responsible for patching the guest operating system?

- **A)** Hypervisor vendor
- **B)** Cloud provider
- **C)** No one; it's automatic
- **D)** Customer

<details><summary>Answer</summary>

**D) Customer** — IaaS customers manage OS and above.

</details>

### 3. `D3-003` · Obj 3.1 · MCQ

In PaaS, the provider manages all of the following EXCEPT:

- **A)** The runtime
- **B)** The OS
- **C)** The customer's application code and data
- **D)** The physical hardware

<details><summary>Answer</summary>

**C) The customer's application code and data** — Customers manage apps and data in PaaS.

</details>

### 4. `D3-004` · Obj 3.1 · Scenario

Developers deploy infrastructure from version-controlled Terraform templates scanned for misconfigurations before deployment. This is:

- **A)** Infrastructure as code
- **B)** SD-WAN
- **C)** Microservices
- **D)** Serverless

<details><summary>Answer</summary>

**A) Infrastructure as code** — IaC makes infrastructure repeatable and testable.

</details>

### 5. `D3-005` · Obj 3.1 · MCQ

A key security benefit of serverless computing is that:

- **A)** Function permissions don't matter
- **B)** All code is automatically secure
- **C)** Logging is unnecessary
- **D)** There is no server OS for the customer to patch

<details><summary>Answer</summary>

**D) There is no server OS for the customer to patch** — The provider manages the runtime; focus shifts to code and permissions.

</details>

### 6. `D3-006` · Obj 3.1 · MCQ

Containers provide weaker isolation than VMs mainly because:

- **A)** They have no network stack
- **B)** They always run as root by law
- **C)** They can't be patched
- **D)** They share the host kernel

<details><summary>Answer</summary>

**D) They share the host kernel** — A kernel exploit can affect all containers on the host.

</details>

### 7. `D3-007` · Obj 3.1 · MCQ

Software-defined networking separates:

- **A)** Users from groups
- **B)** Encryption from hashing
- **C)** Hot sites from cold sites
- **D)** The control plane from the data plane

<details><summary>Answer</summary>

**D) The control plane from the data plane** — SDN centralizes control decisions.

</details>

### 8. `D3-008` · Obj 3.1 · Scenario

An ICS controlling water treatment must prioritize which CIA element?

- **A)** Non-repudiation
- **B)** Confidentiality
- **C)** Anonymity
- **D)** Availability

<details><summary>Answer</summary>

**D) Availability** — Industrial systems prioritize availability and safety.

</details>

### 9. `D3-009` · Obj 3.1 · Scenario

A factory's PLCs cannot be patched without vendor recertification. Best architectural protection?

- **A)** Install antivirus on the PLCs
- **B)** Isolate them on a segmented, air-gapped or tightly firewalled network
- **C)** Move them to a public cloud
- **D)** Expose them via VPN to all staff

<details><summary>Answer</summary>

**B) Isolate them on a segmented, air-gapped or tightly firewalled network** — Segmentation compensates for inability to patch.

</details>

### 10. `D3-010` · Obj 3.1 · MCQ

An application built as many small, independently deployable services communicating via APIs uses:

- **A)** Mainframe architecture
- **B)** Monolithic architecture
- **C)** Peer-to-peer
- **D)** Microservices architecture

<details><summary>Answer</summary>

**D) Microservices architecture** — Microservices increase API attack surface.

</details>

### 11. `D3-011` · Obj 3.1 · MCQ

An operating system that must respond to inputs within strict time limits, such as in a car's braking system, is a(n):

- **A)** SaaS
- **B)** Hypervisor
- **C)** RTOS
- **D)** Container

<details><summary>Answer</summary>

**C) RTOS** — Real-time operating systems guarantee timing.

</details>

### 12. `D3-012` · Obj 3.1 · Scenario

A smart thermostat vendor stopped issuing updates and the devices have hard-coded credentials. Main architecture concern?

- **A)** Federation
- **B)** Data sovereignty
- **C)** Key escrow
- **D)** IoT devices with inability to patch

<details><summary>Answer</summary>

**D) IoT devices with inability to patch** — IoT often lacks patching and secure defaults.

</details>

### 13. `D3-013` · Obj 3.1 · MCQ

Which model combines on-premises infrastructure with public cloud services?

- **A)** Community cloud only
- **B)** Air-gapped network
- **C)** Private cloud only
- **D)** Hybrid cloud

<details><summary>Answer</summary>

**D) Hybrid cloud** — Hybrid mixes on-prem and cloud.

</details>

### 14. `D3-014` · Obj 3.1 · MCQ

Moving to a third-party cloud provider transfers which of these?

- **A)** The need for IAM
- **B)** All accountability for breaches
- **C)** Some operational risk, but not accountability for data
- **D)** Compliance obligations entirely

<details><summary>Answer</summary>

**C) Some operational risk, but not accountability for data** — You can transfer risk partially but remain accountable.

</details>

### 15. `D3-015` · Obj 3.1 · Scenario

A small company wants fast recovery and low maintenance without running its own data center. Which consideration favors cloud?

- **A)** Ease of recovery and reduced management overhead
- **B)** Air-gapping
- **C)** Total physical control
- **D)** Unlimited customization of hardware

<details><summary>Answer</summary>

**A) Ease of recovery and reduced management overhead** — Cloud trades control for convenience and resilience.

</details>

### 16. `D3-016` · Obj 3.1 · MCQ

A centralized architecture's main security drawback is:

- **A)** A single point of failure
- **B)** Hard to monitor
- **C)** Too many administrators
- **D)** Inconsistent policy enforcement

<details><summary>Answer</summary>

**A) A single point of failure** — Centralization simplifies management but concentrates risk.

</details>

### 17. `D3-017` · Obj 3.1 · MCQ

Virtualization sprawl refers to:

- **A)** Shared kernels
- **B)** Hypervisor patching
- **C)** Uncontrolled growth of unmanaged VMs
- **D)** VM escape

<details><summary>Answer</summary>

**C) Uncontrolled growth of unmanaged VMs** — Unmanaged VMs miss patches and monitoring.

</details>

### 18. `D3-018` · Obj 3.1 · MCQ

An embedded system is best described as:

- **A)** A public ledger
- **B)** A dedicated computer within a larger device performing a specific function
- **C)** A cloud tenant
- **D)** A general-purpose desktop

<details><summary>Answer</summary>

**B) A dedicated computer within a larger device performing a specific function** — e.g., a printer controller or medical device.

</details>

### 19. `D3-019` · Obj 3.2 · Scenario

Public web servers must be reachable from the internet while protecting the internal LAN. Where should they be placed?

- **A)** Air-gapped network
- **B)** Internal LAN
- **C)** Screened subnet (DMZ)
- **D)** Management VLAN

<details><summary>Answer</summary>

**C) Screened subnet (DMZ)** — DMZ isolates public-facing services.

</details>

### 20. `D3-020` · Obj 3.2 · Scenario

If a hospital's inline security appliance fails, patient-monitoring traffic must keep flowing. Configure it to:

- **A)** Fail closed
- **B)** Drop all traffic
- **C)** Fail secure
- **D)** Fail open

<details><summary>Answer</summary>

**D) Fail open** — Fail-open prioritizes availability.

</details>

### 21. `D3-021` · Obj 3.2 · Scenario

A bank wants its firewall to block all traffic if the device fails. Configuration?

- **A)** Fail open
- **B)** Tap mode
- **C)** Fail closed
- **D)** Passive mode

<details><summary>Answer</summary>

**C) Fail closed** — Fail-closed prioritizes security.

</details>

### 22. `D3-022` · Obj 3.2 · MCQ

An IDS connected to a SPAN port is operating:

- **A)** Passively via tap/monitor
- **B)** As a jump server
- **C)** Inline and active
- **D)** As a proxy

<details><summary>Answer</summary>

**A) Passively via tap/monitor** — Passive devices see copies of traffic and can't block.

</details>

### 23. `D3-023` · Obj 3.2 · Scenario

Administrators must access servers in a secure zone only through a hardened, monitored intermediary host. This host is a:

- **A)** Load balancer
- **B)** Reverse proxy
- **C)** Honeypot
- **D)** Jump server

<details><summary>Answer</summary>

**D) Jump server** — Jump/bastion hosts concentrate admin access.

</details>

### 24. `D3-024` · Obj 3.2 · Scenario

A company wants to inspect and filter employees' outbound web traffic. Best device?

- **A)** Load balancer
- **B)** Forward proxy
- **C)** Reverse proxy
- **D)** WAF in front of the web server

<details><summary>Answer</summary>

**B) Forward proxy** — Forward proxies act for internal clients.

</details>

### 25. `D3-025` · Obj 3.2 · Scenario

A device in front of the web servers terminates TLS, hides server identities and caches content. Device?

- **A)** IDS
- **B)** Reverse proxy
- **C)** Jump server
- **D)** Forward proxy

<details><summary>Answer</summary>

**B) Reverse proxy** — Reverse proxies protect servers.

</details>

### 26. `D3-026` · Obj 3.2 · Scenario

The company needs to block SQL injection and XSS attacks against its public web app. Best device?

- **A)** Web application firewall
- **B)** NetFlow collector
- **C)** UTM at a branch office
- **D)** Layer 4 firewall

<details><summary>Answer</summary>

**A) Web application firewall** — WAFs inspect HTTP at layer 7.

</details>

### 27. `D3-027` · Obj 3.2 · MCQ

A firewall that identifies applications regardless of port and integrates IPS is a(n):

- **A)** NGFW
- **B)** Proxy ARP
- **C)** Stateless ACL
- **D)** Packet filter

<details><summary>Answer</summary>

**A) NGFW** — Next-generation firewalls are application-aware.

</details>

### 28. `D3-028` · Obj 3.2 · Scenario

A 20-person office wants a single appliance providing firewall, IPS, antivirus, and content filtering. Best choice?

- **A)** WAF
- **B)** UTM
- **C)** HSM
- **D)** Jump server

<details><summary>Answer</summary>

**B) UTM** — Unified threat management bundles features.

</details>

### 29. `D3-029` · Obj 3.2 · MCQ

In 802.1X, the switch is the:

- **A)** Authentication server
- **B)** Supplicant
- **C)** Certificate authority
- **D)** Authenticator

<details><summary>Answer</summary>

**D) Authenticator** — Supplicant = client; authenticator = switch/AP; server = RADIUS.

</details>

### 30. `D3-030` · Obj 3.2 · Scenario

Employees plug unknown laptops into conference-room jacks. Which control authenticates devices before granting network access?

- **A)** 802.1X port-based NAC
- **B)** SNMP traps
- **C)** DNS filtering
- **D)** Port mirroring

<details><summary>Answer</summary>

**A) 802.1X port-based NAC** — 802.1X blocks unauthenticated ports.

</details>

### 31. `D3-031` · Obj 3.2 · MCQ

Which IPsec protocol provides confidentiality?

- **A)** AH
- **B)** GRE
- **C)** IKE phase 1 only
- **D)** ESP

<details><summary>Answer</summary>

**D) ESP** — AH provides integrity only; ESP encrypts.

</details>

### 32. `D3-032` · Obj 3.2 · MCQ

IPsec tunnel mode differs from transport mode in that it:

- **A)** Works only on wireless
- **B)** Encrypts only the payload
- **C)** Encrypts the entire original packet including headers
- **D)** Provides no encryption

<details><summary>Answer</summary>

**C) Encrypts the entire original packet including headers** — Tunnel mode is used site-to-site.

</details>

### 33. `D3-033` · Obj 3.2 · Scenario

Two offices need a permanent encrypted connection across the internet. Best solution?

- **A)** Telnet tunnel
- **B)** Site-to-site IPsec VPN
- **C)** Remote-access SSL VPN per user
- **D)** WPA3 bridge

<details><summary>Answer</summary>

**B) Site-to-site IPsec VPN** — Site-to-site VPN links networks.

</details>

### 34. `D3-034` · Obj 3.2 · Scenario

A company with many branches wants cloud-delivered networking combined with SWG, CASB, ZTNA and FWaaS. This is:

- **A)** NAC
- **B)** SASE
- **C)** SD-WAN alone
- **D)** MPLS

<details><summary>Answer</summary>

**B) SASE** — Secure Access Service Edge converges networking and security.

</details>

### 35. `D3-035` · Obj 3.2 · MCQ

SD-WAN primarily provides:

- **A)** Intelligent routing over multiple WAN links
- **B)** Endpoint antivirus
- **C)** Physical security
- **D)** Certificate revocation

<details><summary>Answer</summary>

**A) Intelligent routing over multiple WAN links** — SD-WAN manages WAN paths dynamically.

</details>

### 36. `D3-036` · Obj 3.2 · Scenario

An IPS is deployed inline to automatically drop malicious packets. This is an example of:

- **A)** Active, inline device placement
- **B)** Fail-open honeynet
- **C)** Tap mode
- **D)** Passive monitoring

<details><summary>Answer</summary>

**A) Active, inline device placement** — Inline devices can block.

</details>

### 37. `D3-037` · Obj 3.2 · MCQ

A load balancer improves security posture mainly by:

- **A)** Hashing passwords
- **B)** Increasing availability and absorbing traffic spikes
- **C)** Enforcing MFA
- **D)** Encrypting data at rest

<details><summary>Answer</summary>

**B) Increasing availability and absorbing traffic spikes** — Distributes load and removes single points of failure.

</details>

### 38. `D3-038` · Obj 3.2 · Scenario

When selecting a firewall, the team weighs licensing cost, PCI requirements and staff skills. Which factors are these?

- **A)** Data sovereignty
- **B)** Fail modes
- **C)** Cost, compliance, and ease of management
- **D)** Attack surface reduction only

<details><summary>Answer</summary>

**C) Cost, compliance, and ease of management** — Selection of effective controls considers these.

</details>

### 39. `D3-039` · Obj 3.2 · MCQ

Reducing the number of exposed services and open ports reduces:

- **A)** RPO
- **B)** Key length
- **C)** Attack surface
- **D)** Latency

<details><summary>Answer</summary>

**C) Attack surface** — Fewer entry points mean less exposure.

</details>

### 40. `D3-040` · Obj 3.2 · Scenario

Sensors are placed at the network edge and between internal zones to collect traffic for analysis. This illustrates:

- **A)** Fail-closed configuration
- **B)** Tokenization
- **C)** Device placement to gain visibility across zones
- **D)** Data masking

<details><summary>Answer</summary>

**C) Device placement to gain visibility across zones** — Placement determines what you can see.

</details>

### 41. `D3-041` · Obj 3.2 · MCQ

Which layer does a traditional stateful packet-filtering firewall primarily operate at?

- **A)** Layer 7 only
- **B)** Layer 3/4
- **C)** Layer 2 only
- **D)** Layer 1

<details><summary>Answer</summary>

**B) Layer 3/4** — It inspects IPs, ports and connection state.

</details>

### 42. `D3-042` · Obj 3.2 · Scenario

Remote employees need secure access to specific internal apps, verified per session based on identity and device posture, without full network access. Best solution?

- **A)** Traditional full-tunnel VPN
- **B)** ZTNA
- **C)** Port forwarding
- **D)** Open RDP

<details><summary>Answer</summary>

**B) ZTNA** — Zero trust network access grants per-app access.

</details>

### 43. `D3-043` · Obj 3.2 · MCQ

EAP is used in 802.1X to:

- **A)** Carry authentication methods between supplicant and server
- **B)** Sign code
- **C)** Block SQL injection
- **D)** Encrypt disk drives

<details><summary>Answer</summary>

**A) Carry authentication methods between supplicant and server** — EAP is the authentication framework.

</details>

### 44. `D3-044` · Obj 3.3 · MCQ

Data being processed in RAM is in which state?

- **A)** Archived
- **B)** In transit
- **C)** In use
- **D)** At rest

<details><summary>Answer</summary>

**C) In use** — In use = actively processed.

</details>

### 45. `D3-045` · Obj 3.3 · Scenario

A laptop with customer data is stolen. Which protects data at rest?

- **A)** DNSSEC
- **B)** TLS
- **C)** IPsec
- **D)** Full-disk encryption

<details><summary>Answer</summary>

**D) Full-disk encryption** — At-rest protections secure stored data.

</details>

### 46. `D3-046` · Obj 3.3 · Scenario

Data moving between a browser and web server is protected by:

- **A)** TLS
- **B)** Data masking
- **C)** Tokenization vault
- **D)** BitLocker

<details><summary>Answer</summary>

**A) TLS** — TLS secures data in transit.

</details>

### 47. `D3-047` · Obj 3.3 · Scenario

EU regulators require that citizen data stored by a Canadian firm remain subject to EU law. The concept is:

- **A)** Data minimization
- **B)** Data sovereignty
- **C)** Data retention
- **D)** Data masking

<details><summary>Answer</summary>

**B) Data sovereignty** — Data is subject to the laws of where it resides/originates.

</details>

### 48. `D3-048` · Obj 3.3 · Scenario

A streaming service blocks content based on the user's country. This is:

- **A)** Tokenization
- **B)** Data masking
- **C)** Steganography
- **D)** Geolocation restriction

<details><summary>Answer</summary>

**D) Geolocation restriction** — Geographic restrictions limit by location.

</details>

### 49. `D3-049` · Obj 3.3 · MCQ

Which classification is typically the LEAST sensitive?

- **A)** Sensitive
- **B)** Confidential
- **C)** Public
- **D)** Restricted

<details><summary>Answer</summary>

**C) Public** — Public data can be freely released.

</details>

### 50. `D3-050` · Obj 3.3 · MCQ

Customer health records protected by HIPAA are an example of:

- **A)** Regulated data
- **B)** Public data
- **C)** Non-human-readable only
- **D)** Trade secret

<details><summary>Answer</summary>

**A) Regulated data** — Regulated data has legal protection requirements.

</details>

### 51. `D3-051` · Obj 3.3 · MCQ

A secret recipe protected by NDA rather than patent is:

- **A)** Trade secret
- **B)** Legal data
- **C)** Public data
- **D)** Regulated data

<details><summary>Answer</summary>

**A) Trade secret** — Trade secrets derive value from secrecy.

</details>

### 52. `D3-052` · Obj 3.3 · Scenario

Developers need realistic test data without exposing real customer names. Best method?

- **A)** Full-disk encryption
- **B)** Data masking
- **C)** Steganography
- **D)** Hashing passwords

<details><summary>Answer</summary>

**B) Data masking** — Masking substitutes realistic fake values.

</details>

### 53. `D3-053` · Obj 3.3 · MCQ

Which method permanently transforms data so the original cannot be recovered but can be verified?

- **A)** Tokenization
- **B)** Encryption
- **C)** Hashing
- **D)** Masking via vault

<details><summary>Answer</summary>

**C) Hashing** — Hashes are one-way.

</details>

### 54. `D3-054` · Obj 3.3 · Scenario

To ensure only finance staff can open budget files, the admin sets NTFS permissions. This method is:

- **A)** Segmentation
- **B)** Obfuscation
- **C)** Permission restrictions
- **D)** Geolocation

<details><summary>Answer</summary>

**C) Permission restrictions** — Restricting access via permissions.

</details>

### 55. `D3-055` · Obj 3.3 · MCQ

Binary data such as an encrypted blob is considered:

- **A)** Public data
- **B)** Trade secret
- **C)** Legal data
- **D)** Non-human-readable data

<details><summary>Answer</summary>

**D) Non-human-readable data** — Data that requires software to interpret.

</details>

### 56. `D3-056` · Obj 3.3 · Scenario

Sensitive databases are placed in a separate network zone with strict firewall rules. Data protection method?

- **A)** Segmentation
- **B)** Hashing
- **C)** Masking
- **D)** Tokenization

<details><summary>Answer</summary>

**A) Segmentation** — Segmentation separates sensitive data.

</details>

### 57. `D3-057` · Obj 3.3 · MCQ

Which technology protects data in use by isolating it inside the CPU during processing?

- **A)** DLP at the gateway
- **B)** Full-disk encryption
- **C)** TLS 1.3
- **D)** Secure enclave / confidential computing

<details><summary>Answer</summary>

**D) Secure enclave / confidential computing** — Enclaves protect data while it's processed.

</details>

### 58. `D3-058` · Obj 3.3 · MCQ

Obfuscation's main goal is to:

- **A)** Guarantee integrity
- **B)** Speed up processing
- **C)** Provide non-repudiation
- **D)** Make data or code hard to understand

<details><summary>Answer</summary>

**D) Make data or code hard to understand** — e.g., code obfuscation hinders reverse engineering.

</details>

### 59. `D3-059` · Obj 3.3 · Scenario

A contract dispute's evidence and correspondence are classified as:

- **A)** Public data
- **B)** Trade secret
- **C)** Financial data only
- **D)** Legal data

<details><summary>Answer</summary>

**D) Legal data** — Legal information has retention and privilege implications.

</details>

### 60. `D3-060` · Obj 3.4 · Scenario

A business needs operations restored within an hour of a disaster with current data. Best site?

- **A)** Hot site
- **B)** Cold site
- **C)** Mobile site with no data
- **D)** Warm site

<details><summary>Answer</summary>

**A) Hot site** — Hot sites are fully equipped and synced.

</details>

### 61. `D3-061` · Obj 3.4 · Scenario

A startup can tolerate several days of downtime and wants the cheapest recovery site. Best choice?

- **A)** Hot site
- **B)** Active-active cluster
- **C)** Warm site
- **D)** Cold site

<details><summary>Answer</summary>

**D) Cold site** — Cold sites have space and power only.

</details>

### 62. `D3-062` · Obj 3.4 · MCQ

A site with hardware installed and periodic data restores, ready in hours to days, is a:

- **A)** Cold site
- **B)** Honeynet
- **C)** Warm site
- **D)** Hot site

<details><summary>Answer</summary>

**C) Warm site** — Warm is a middle ground.

</details>

### 63. `D3-063` · Obj 3.4 · Scenario

Ransomware encrypted the primary DB and the encryption was instantly copied to the replica. Lesson?

- **A)** Use a cold site
- **B)** Add a UPS
- **C)** Use a WAF
- **D)** Replication is not a backup; keep versioned/offline backups

<details><summary>Answer</summary>

**D) Replication is not a backup; keep versioned/offline backups** — Replication copies corruption too.

</details>

### 64. `D3-064` · Obj 3.4 · MCQ

A UPS is primarily used to:

- **A)** Replace backups
- **B)** Filter malware
- **C)** Provide short-term power until generators start or systems shut down gracefully
- **D)** Provide power for weeks

<details><summary>Answer</summary>

**C) Provide short-term power until generators start or systems shut down gracefully** — UPS bridges brief outages.

</details>

### 65. `D3-065` · Obj 3.4 · Scenario

Restoring requires the last full backup plus every backup since then. Which backup type is in use?

- **A)** Differential
- **B)** Full only
- **C)** Snapshot
- **D)** Incremental

<details><summary>Answer</summary>

**D) Incremental** — Incrementals capture changes since the last backup of any type.

</details>

### 66. `D3-066` · Obj 3.4 · Scenario

Restore requires the last full backup plus only the most recent backup. Which type?

- **A)** Journaling
- **B)** Copy
- **C)** Differential
- **D)** Incremental

<details><summary>Answer</summary>

**C) Differential** — Differentials capture changes since the last full.

</details>

### 67. `D3-067` · Obj 3.4 · MCQ

Discussion-based walkthrough of a disaster scenario with stakeholders is a:

- **A)** Simulation with live systems
- **B)** Parallel processing test
- **C)** Tabletop exercise
- **D)** Failover test

<details><summary>Answer</summary>

**C) Tabletop exercise** — Tabletops are low-cost discussions.

</details>

### 68. `D3-068` · Obj 3.4 · MCQ

Running the backup system alongside production to verify it processes correctly is:

- **A)** Snapshot
- **B)** Parallel processing
- **C)** Tabletop
- **D)** Cold failover

<details><summary>Answer</summary>

**B) Parallel processing** — Both systems process simultaneously.

</details>

### 69. `D3-069` · Obj 3.4 · Scenario

A company places data centers in Montreal and Vancouver so one regional disaster doesn't stop operations. Concept?

- **A)** Capacity planning
- **B)** Journaling
- **C)** Geographic dispersion
- **D)** Platform diversity

<details><summary>Answer</summary>

**C) Geographic dispersion** — Spread sites across regions.

</details>

### 70. `D3-070` · Obj 3.4 · Scenario

Using both AWS and Azure so a single provider outage doesn't halt services is:

- **A)** Air gap
- **B)** Community cloud
- **C)** Multi-cloud
- **D)** Hybrid cloud

<details><summary>Answer</summary>

**C) Multi-cloud** — Multiple providers avoid vendor single points of failure.

</details>

### 71. `D3-071` · Obj 3.4 · MCQ

Using firewalls from two different vendors so one vulnerability doesn't affect both layers is:

- **A)** Geographic dispersion
- **B)** Platform diversity
- **C)** Journaling
- **D)** Clustering

<details><summary>Answer</summary>

**B) Platform diversity** — Vendor diversity reduces common-mode failure.

</details>

### 72. `D3-072` · Obj 3.4 · MCQ

Active/passive servers where the standby takes over on failure describes:

- **A)** Tabletop
- **B)** Load balancing active/active
- **C)** Clustering/failover
- **D)** Cold site

<details><summary>Answer</summary>

**C) Clustering/failover** — Failover clusters provide HA.

</details>

### 73. `D3-073` · Obj 3.4 · MCQ

A point-in-time image of a VM's state is a:

- **A)** Journal
- **B)** Differential
- **C)** Replica
- **D)** Snapshot

<details><summary>Answer</summary>

**D) Snapshot** — Snapshots allow fast rollback.

</details>

### 74. `D3-074` · Obj 3.4 · Scenario

Planning ensures enough trained staff, hardware and bandwidth exist for peak season. This is:

- **A)** Geographic dispersion
- **B)** Change management
- **C)** COOP testing
- **D)** Capacity planning

<details><summary>Answer</summary>

**D) Capacity planning** — Covers people, technology and infrastructure.

</details>

### 75. `D3-075` · Obj 3.4 · MCQ

A plan to keep essential functions running during a major disruption is:

- **A)** Continuity of operations (COOP)
- **B)** Change management
- **C)** Incident response playbook only
- **D)** Acceptable use policy

<details><summary>Answer</summary>

**A) Continuity of operations (COOP)** — COOP focuses on sustaining critical functions.

</details>

### 76. `D3-076` · Obj 3.4 · Scenario

Backup tapes sent offsite contain unencrypted customer data and one is lost in transit. Which backup consideration was missed?

- **A)** Snapshots
- **B)** Journaling
- **C)** Encryption of backups
- **D)** Frequency

<details><summary>Answer</summary>

**C) Encryption of backups** — Backups must be encrypted.

</details>

### 77. `D3-077` · Obj 3.4 · MCQ

Journaling in backup/recovery means:

- **A)** Load balancing logs
- **B)** Writing a diary of incidents
- **C)** Recording changes so the system can be restored to a consistent state
- **D)** Copying to a cold site

<details><summary>Answer</summary>

**C) Recording changes so the system can be restored to a consistent state** — Journals log transactions for recovery.

</details>

### 78. `D3-078` · Obj 3.4 · Scenario

During a failover test, the secondary site took 9 hours to come online, but the RTO is 4 hours. What should happen?

- **A)** Accept since the test passed
- **B)** Lower the RTO to 2 hours
- **C)** Cancel future testing
- **D)** Improve the recovery design and retest

<details><summary>Answer</summary>

**D) Improve the recovery design and retest** — The test revealed a gap against RTO.

</details>

### 79. `D3-079` · Obj 3.4 · MCQ

A generator is best for:

- **A)** Encrypting backups
- **B)** Millisecond power drops only
- **C)** Long-duration power outages
- **D)** Load balancing

<details><summary>Answer</summary>

**C) Long-duration power outages** — Generators sustain extended outages.

</details>

### 80. `D3-080` · Obj 3.4 · Scenario

The team wants recovery points every 15 minutes for a database. Which approach best fits?

- **A)** Weekly full backups
- **B)** Annual archives
- **C)** Frequent snapshots or log shipping/replication with versioned backups
- **D)** Monthly tapes

<details><summary>Answer</summary>

**C) Frequent snapshots or log shipping/replication with versioned backups** — Backup frequency drives achievable RPO.

</details>

### 81. `D3-081` · Obj 3.1 · Scenario

A company runs workloads in its own data center with full control but high capital cost. This is:

- **A)** Public cloud IaaS
- **B)** Serverless
- **C)** On-premises
- **D)** SaaS

<details><summary>Answer</summary>

**C) On-premises** — On-prem offers control at a cost.

</details>

### 82. `D3-082` · Obj 3.2 · Scenario

Wireless guest users must be kept away from corporate resources. Best design?

- **A)** Same VLAN with a strong PSK
- **B)** Separate guest VLAN/SSID with internet-only access
- **C)** Disable SSID broadcast
- **D)** WPA3 on the corporate SSID only

<details><summary>Answer</summary>

**B) Separate guest VLAN/SSID with internet-only access** — Security zones separate trust levels.

</details>

### 83. `D3-083` · Obj 3.2 · MCQ

A layer 7 firewall can make decisions based on:

- **A)** Only MAC addresses
- **B)** Only IP addresses
- **C)** Application content such as URLs and HTTP methods
- **D)** Only port numbers

<details><summary>Answer</summary>

**C) Application content such as URLs and HTTP methods** — Application-layer inspection.

</details>

### 84. `D3-084` · Obj 3.3 · Scenario

DLP flags an email containing 50 credit card numbers leaving the company. What data state is being protected?

- **A)** At rest
- **B)** In transit
- **C)** In use
- **D)** Archived

<details><summary>Answer</summary>

**B) In transit** — Email leaving the network is in motion.

</details>

### 85. `D3-085` · Obj 3.1 · MCQ

High availability is commonly expressed as:

- **A)** An ALE value
- **B)** A percentage of uptime such as 99.999%
- **C)** A key length
- **D)** A CVSS score

<details><summary>Answer</summary>

**B) A percentage of uptime such as 99.999%** — "Five nines" ≈ 5 minutes downtime per year.

</details>

### 86. `D3-086` · Obj 3.2 · Scenario

A management VLAN for switches is reachable from user VLANs. What principle is violated?

- **A)** Key escrow
- **B)** Load balancing
- **C)** Security zones/segmentation
- **D)** Fail-open

<details><summary>Answer</summary>

**C) Security zones/segmentation** — Management traffic should be isolated.

</details>

### 87. `D3-087` · Obj 3.4 · Scenario

After a fire, systems are restored but staff don't know who to call. What should have been tested?

- **A)** Communication and roles in the DR plan via exercises
- **B)** Backup encryption
- **C)** Firewall fail mode
- **D)** Data masking

<details><summary>Answer</summary>

**A) Communication and roles in the DR plan via exercises** — Testing includes people and process, not just tech.

</details>

### 88. `D3-088` · Obj 3.2 · Scenario

A web server in the DMZ is compromised. Which design limits the attacker's ability to reach the internal database?

- **A)** A flat network with one firewall
- **B)** Placing the DB in the DMZ too
- **C)** Disabling the DMZ firewall logs
- **D)** A second firewall between the DMZ and internal network allowing only the required DB port from the web server

<details><summary>Answer</summary>

**D) A second firewall between the DMZ and internal network allowing only the required DB port from the web server** — Layered screened-subnet design restricts lateral movement.

</details>

### 89. `D3-089` · Obj 3.3 · Scenario

A company wants to keep only the minimum personal data needed for a service and delete the rest. Principle?

- **A)** Geofencing
- **B)** Data sovereignty
- **C)** Tokenization
- **D)** Data minimization

<details><summary>Answer</summary>

**D) Data minimization** — Collect and retain only what is necessary.

</details>

### 90. `D3-090` · Obj 3.1 · Scenario

A cloud workload must scale from 10 to 10,000 users in minutes during ticket sales. Which architecture consideration is this?

- **A)** Risk transference
- **B)** Inability to patch
- **C)** Power
- **D)** Scalability

<details><summary>Answer</summary>

**D) Scalability** — Elastic scaling is a key cloud consideration.

</details>
