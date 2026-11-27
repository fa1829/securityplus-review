# Day 13 of 22 — Network Architecture: Segmentation, DMZ, Zero Trust, SASE, SD-WAN, Microsegmentation

**📅 June 20, 2026 | ⏳ 10 days until exam (June 30)**

---

## BRIEFING

### Why This Topic Matters
Network architecture questions are scenario-heavy on the SY0-701. CompTIA loves to give you a business problem and ask *which architectural concept* solves it. You must know what each term does, when to use it, and what it's NOT.

---

### Core Concepts

#### 1. Network Segmentation
Dividing a network into separate zones/segments to limit lateral movement and contain breaches.

- **Why:** If attackers compromise one segment, they can't freely pivot to others.
- **How:** VLANs, firewalls, ACLs, subnets
- **Exam trap:** Segmentation ≠ isolation. Segmented networks still communicate; isolated networks do not.

#### 2. DMZ (Demilitarized Zone)
A network segment that sits **between** the internal network and the internet. Hosts public-facing services (web servers, mail servers, DNS).

```
Internet → [Firewall 1] → DMZ (public servers) → [Firewall 2] → Internal Network
```

- **Key:** Two firewalls = screened subnet (stronger). One firewall with three legs = simpler but less secure.
- **Exam trap:** DMZ hosts are reachable from the internet but should NOT have direct access to the internal LAN. Traffic from DMZ to internal must pass through the inner firewall.

#### 3. Zero Trust Architecture (ZTA)
**"Never trust, always verify."** No user, device, or network location is trusted by default — even if inside the perimeter.

Core tenets:
- **Verify explicitly** — authenticate and authorize every request
- **Least privilege access** — users/devices get minimum necessary access
- **Assume breach** — design as if attackers are already inside

Key components:
| Component | Function |
|-----------|----------|
| **Policy Engine** | Decides whether to grant access |
| **Policy Administrator** | Enforces the decision (issues tokens, configures sessions) |
| **Policy Enforcement Point (PEP)** | Gateway that allows/blocks traffic based on policy |

**Exam trap:** Zero Trust is an *architecture/philosophy*, not a single product. SASE and microsegmentation are *implementations* of Zero Trust principles.

#### 4. Microsegmentation
Fine-grained segmentation applied at the **workload/application level**, not just at the network level.

- Uses software-defined policies, not physical VLANs
- Common in cloud and data center environments
- Limits east-west (lateral) traffic inside the data center
- **Example:** Each VM or container has its own firewall policy

**Exam trap:** Traditional segmentation stops north-south traffic (in/out). Microsegmentation stops **east-west** (lateral, internal) traffic.

#### 5. SASE (Secure Access Service Edge)
Pronounced "sassy." Combines **network access** (SD-WAN) and **security services** (CASB, FWaaS, SWG, ZTNA) into a **single cloud-delivered service**.

Components:
- **SD-WAN** — intelligent WAN routing
- **CASB** — cloud app visibility and control
- **FWaaS** (Firewall-as-a-Service) — cloud firewall
- **SWG** (Secure Web Gateway) — web filtering
- **ZTNA** (Zero Trust Network Access) — replaces VPN with identity-based access

**Use case:** Remote workforce, branch offices, cloud-first organizations that need consistent security policy everywhere.

**Exam trap:** SASE is the *whole package* (network + security). SSE (Security Service Edge) is SASE *minus* the SD-WAN component (security only).

#### 6. SD-WAN (Software-Defined Wide Area Network)
Uses software to manage and optimize WAN connections across multiple link types (MPLS, broadband, LTE).

- **Why:** Replaces expensive MPLS with cheaper internet links while maintaining performance and security
- **Feature:** Intelligent path selection — routes traffic over the best available link
- **Security concern:** If SD-WAN traffic isn't encrypted, it's exposed on public internet links. Pair with IPSec or TLS.

**Exam trap:** SD-WAN is a *networking* technology. It becomes SASE only when security services are added on top.

---

### Confusion Busters

| Term | Remember It As |
|------|---------------|
| **DMZ** | The "lobby" — public can enter, but can't get to the back office |
| **Zero Trust** | Everyone is a stranger until proven otherwise, every single time |
| **Microsegmentation** | East-west firewall for each individual workload |
| **SASE** | SD-WAN + all your cloud security tools = one service |
| **SD-WAN** | Smart GPS routing for your WAN links |
| **Screened subnet** | Another name for a dual-firewall DMZ setup |

---

### 🎯 EXAM TIPS

**Tip 1 — "Screened subnet" = DMZ**
CompTIA uses the term "screened subnet" as often as "DMZ." They mean the same thing. Don't let the terminology surprise you.

**Tip 2 — Zero Trust ≠ VPN replacement (but ZTNA is)**
Zero Trust is the concept. ZTNA (Zero Trust Network Access) is what specifically replaces VPN in a Zero Trust model. If the question asks what *replaces VPN in a Zero Trust architecture*, the answer is **ZTNA**, not "Zero Trust."

**Tip 3 — SASE vs. SSE**
If the scenario mentions SD-WAN *plus* security services → **SASE**. If it's *only* security services (no WAN routing) → **SSE**. This distinction appeared on recent exam versions.

---

## PRACTICE TEST — Day 13

*~9 questions on today's topic + ~6 review questions on past weak areas*

---

**Q1.** A company wants to host a public web server that customers can access from the internet while keeping it isolated from internal HR and finance systems. Which network architecture best accomplishes this?

- A) Zero Trust Architecture  
- B) Microsegmentation  
- C) Screened subnet (DMZ)  
- D) SD-WAN  

---

**Q2.** An organization has implemented a policy where every access request — whether from inside or outside the corporate network — requires authentication and authorization before being granted. No implicit trust is given based on network location. This BEST describes:

- A) Defense in depth  
- B) Zero Trust Architecture  
- C) Network segmentation  
- D) A screened subnet  

---

**Q3.** A cloud-native company wants to reduce east-west traffic between individual workloads in their data center to limit lateral movement by attackers. Which solution is MOST appropriate?

- A) DMZ  
- B) SD-WAN  
- C) Microsegmentation  
- D) VLAN segmentation  

---

**Q4.** An organization has remote employees, branch offices, and heavy cloud application usage. They want a single cloud-delivered solution that provides both WAN optimization/routing and consistent security policy (web filtering, CASB, ZTNA) across all locations. What should they implement?

- A) SD-WAN  
- B) MPLS  
- C) SASE  
- D) VPN concentrator  

---

**Q5.** A network architect is designing a system where traffic from the public-facing web server to the internal database server must pass through a second firewall. This design is BEST described as:

- A) Single-firewall DMZ  
- B) Microsegmented VLAN  
- C) Screened subnet with dual firewalls  
- D) Zero Trust enforcement point  

---

**Q6.** Which component in a Zero Trust Architecture is responsible for actually allowing or blocking traffic based on the access decision?

- A) Policy Engine  
- B) Policy Administrator  
- C) Policy Enforcement Point  
- D) Identity Provider  

---

**Q7.** A company is replacing expensive MPLS links with a combination of broadband internet and LTE connections, using software to intelligently route traffic based on application type, performance, and cost. This is an example of:

- A) SASE  
- B) SD-WAN  
- C) MPLS failover  
- D) Zero Trust Network Access  

---

**Q8.** An organization implements SASE but only wants the security components — CASB, SWG, and ZTNA — without the WAN routing features. This is referred to as:

- A) SD-WAN  
- B) FWaaS  
- C) SSE (Security Service Edge)  
- D) SASE lite  

---

**Q9.** A security analyst explains that a design allows internet users to reach the company's web and email servers, but those servers have NO direct path to the internal corporate LAN. Which term BEST describes the zone where these servers are placed?

- A) Intranet  
- B) DMZ  
- C) Extranet  
- D) Internal segment  

---

**Q10 — REVIEW (D5 Governance).** A document that states "all passwords must be a minimum of 12 characters and include at least one special character" is BEST classified as:

- A) Policy  
- B) Standard  
- C) Guideline  
- D) Procedure  

---

**Q11 — REVIEW (D5 Compliance).** A retail company stores, processes, and transmits customer credit card data. Which compliance framework is MANDATORY for them?

- A) HIPAA  
- B) GDPR  
- C) PCI DSS  
- D) SOX  

---

**Q12 — REVIEW (D1 Controls).** A company places a security camera in the server room. Before an attacker could actually do anything harmful, the camera's presence may cause them to abandon the attempt. This is BEST described as which type of security control?

- A) Detective  
- B) Deterrent  
- C) Preventive  
- D) Compensating  

---

**Q13 — REVIEW (D4 Vulnerability Management).** A vulnerability scanner flags a service as vulnerable to a known CVE. After investigation, the security team finds the system has a compensating control that completely mitigates the risk. The initial scanner finding is BEST described as:

- A) True positive  
- B) True negative  
- C) False positive  
- D) False negative  

---

**Q14 — REVIEW (D4 Incident Response).** During an incident response exercise, the team talks through a simulated ransomware attack scenario verbally without actually executing any technical steps. This is called:

- A) Penetration test  
- B) Red team exercise  
- C) Tabletop exercise  
- D) Parallel test  

---

**Q15 — EXAM TRAP (Network Architecture).** An organization wants to implement Zero Trust and is specifically looking for a technology that will replace their legacy VPN for remote users, providing identity-based, application-level access. What should they deploy?

- A) Zero Trust Architecture  
- B) SASE  
- C) ZTNA (Zero Trust Network Access)  
- D) SD-WAN  

---

## ANSWER KEY (for Faisal — grade yourself first!)

*Scroll down after answering all 15...*

&nbsp;

&nbsp;

&nbsp;

---

### Answer Key

| Q | Answer | Topic |
|---|--------|-------|
| 1 | **C** | DMZ/Screened subnet for public servers |
| 2 | **B** | Zero Trust — verify every request regardless of location |
| 3 | **C** | Microsegmentation — east-west/workload-level |
| 4 | **C** | SASE — WAN + security in one cloud service |
| 5 | **C** | Dual-firewall screened subnet |
| 6 | **C** | PEP enforces; Policy Engine decides; Policy Admin configures |
| 7 | **B** | SD-WAN — WAN routing only, no security stack |
| 8 | **C** | SSE = SASE minus SD-WAN |
| 9 | **B** | DMZ — public-facing, isolated from internal LAN |
| 10 | **B** | Standard — specific, measurable, mandatory requirement |
| 11 | **C** | PCI DSS — credit card data |
| 12 | **B** | Deterrent — discourages without directly preventing |
| 13 | **C** | False positive — flagged as vulnerable but actually mitigated |
| 14 | **C** | Tabletop — verbal walkthrough, no technical execution |
| 15 | **C** | ZTNA specifically replaces VPN in Zero Trust model |

---

**Reply with your answers (e.g., 1-C, 2-B, 3-A...) and I'll grade you.**

---

*Day 14 preview: Secure Protocols — TLS 1.3, SSH, SFTP, DNSSEC, S/MIME, IPSec*
