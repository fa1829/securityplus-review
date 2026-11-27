# Day 13 of 22 — Network Architecture: Segmentation, DMZ, Zero Trust, SASE, SD-WAN, Microsegmentation

**📅 June 20, 2026 | ⏰ 10 days until your exam (June 30)**

**Domain: D3 — Architecture and Design (currently your 2nd strongest at 83% — let's keep it there)**

---

## BRIEFING

### Core Concept: Why Network Architecture Matters

The Security+ exam heavily tests your ability to *recommend* the right architecture control for a given scenario. You won't just identify what these are — you'll need to pick between them when given a business problem.

---

### 1. Network Segmentation

**What it is:** Dividing a network into isolated zones to contain breaches and limit lateral movement.

**Key implementations:**
- **VLANs** — logical segmentation at Layer 2; same physical switch, different broadcast domains
- **Subnets** — Layer 3 segmentation via IP addressing
- **Air gaps** — physical isolation (used in critical infrastructure, classified environments)
- **Screened subnet (DMZ)** — a separate zone between the internet and internal network

**Why it matters for the exam:** Segmentation is a *preventive* and *architectural* control. If a question asks "how do you limit damage if one system is compromised?" → segmentation/microsegmentation is the answer.

---

### 2. DMZ (Demilitarized Zone) / Screened Subnet

**What it is:** A buffer network zone sitting between the untrusted internet and the trusted internal network. Hosts public-facing services (web servers, mail relays, DNS servers).

**Architecture:**
```
Internet → [Firewall 1] → DMZ (web/mail/DNS) → [Firewall 2] → Internal Network
```

**CompTIA prefers the term "screened subnet"** over DMZ on the SY0-701 exam. If you see "screened subnet" — it's the DMZ.

**Mnemonic:** DMZ = **D**irty **M**iddle **Z**one — it's not trusted (internet-facing) but also not fully internal.

---

### 3. Zero Trust Architecture (ZTA)

**What it is:** A security model that eliminates implicit trust. *Every* user, device, and session must be continuously verified — even if they're already inside the network.

**Core principles:**
- **Never trust, always verify**
- **Assume breach** — act as if attackers are already inside
- **Least privilege access** — grant minimum permissions needed
- **Continuous validation** — not just at login, but throughout the session

**Key components:**
| Component | Role |
|-----------|------|
| **Policy Decision Point (PDP)** | Makes access decisions (the "brain") |
| **Policy Enforcement Point (PEP)** | Enforces the PDP's decisions (the "gate") |
| **Identity Provider (IdP)** | Authenticates users (e.g., Azure AD, Okta) |
| **MFA** | Required for continuous verification |

**Exam trap:** Zero Trust is NOT a product you buy — it's an *architecture/model*. Questions may describe a VPN-based environment and ask what's missing for Zero Trust → answer relates to continuous verification or eliminating implicit trust.

**Contrast with traditional security:**
- **Traditional (Castle and Moat):** Trust everyone inside the perimeter
- **Zero Trust:** Trust no one, verify everything, everywhere

---

### 4. SASE (Secure Access Service Edge)

**What it is:** A cloud-delivered framework that combines network security and WAN capabilities into a single service. Pronounced "sassy."

**What SASE bundles together:**
- SD-WAN (network connectivity)
- CASB (cloud access security)
- SWG — Secure Web Gateway (web filtering)
- ZTNA — Zero Trust Network Access (replaces VPN)
- FWaaS — Firewall as a Service

**When to recommend SASE:** Distributed workforce, remote workers, cloud-first organizations that need security AND connectivity without backhauling traffic to a central datacenter.

**Mnemonic:** **SASE = Security + Networking delivered from the cloud edge**

---

### 5. SD-WAN (Software-Defined Wide Area Network)

**What it is:** Uses software to control WAN connections, allowing dynamic routing across multiple links (MPLS, broadband, LTE) based on policy.

**Security relevance:**
- Centralized policy management
- Encrypted tunnels between sites
- Can segment traffic intelligently

**Exam distinction:**
- **SD-WAN** = primarily a *networking* solution with security benefits
- **SASE** = SD-WAN + full security stack in the cloud

If a question asks about replacing expensive MPLS links with flexible internet-based WAN → **SD-WAN**
If a question asks about securing remote workers without a VPN, cloud-delivered → **SASE/ZTNA**

---

### 6. Microsegmentation

**What it is:** Granular segmentation applied at the *individual workload or application level*, typically in cloud or virtualized environments. Goes far beyond VLANs.

**How it differs from regular segmentation:**

| | Network Segmentation | Microsegmentation |
|--|--|--|
| Granularity | Network zones (VLANs/subnets) | Individual workloads/VMs/containers |
| Enforcement | Firewall/router | Software-defined, host-based |
| Use case | East-west traffic between zones | East-west traffic between workloads *within* a zone |
| Best for | Traditional networks | Cloud, data centers, containers |

**Why microsegmentation matters:** Attackers who breach one VM can't laterally move to adjacent VMs even in the same VLAN. This is the "assume breach" principle in practice.

**Mnemonic:** Micro = smaller than VLAN segmentation → applies inside the zone, not just between zones.

---

### 7. Network Access Control (NAC)

**What it is:** Enforces security policies before allowing a device onto the network. Checks device health (patched? AV running? compliant?) before granting access.

**Key concept — posture assessment:** NAC evaluates the security *posture* of a device. Unhealthy devices get quarantined or given limited access.

**802.1X:** The standard protocol for port-based NAC — used with RADIUS for authentication.

---

### Key Confusables for the Exam

| Term | Key Distinction |
|------|----------------|
| **DMZ / Screened Subnet** | Same thing — CompTIA calls it "screened subnet" |
| **Zero Trust vs VPN** | VPN grants network-level access after auth; ZT grants app-level access continuously |
| **SASE vs SD-WAN** | SD-WAN = WAN optimization; SASE = SD-WAN + full security stack |
| **Microsegmentation vs VLAN** | VLAN = zone-level; Microseg = workload-level (finer) |
| **NAC vs Zero Trust** | NAC checks device posture at entry; ZT continuously validates identity + device throughout session |

---

### 3 EXAM TIPS

**Tip 1 — "Screened subnet" IS the DMZ.**
CompTIA SY0-701 replaced the term "DMZ" with "screened subnet" in official objectives. If you see screened subnet on the exam → think DMZ. Don't second-guess it.

**Tip 2 — Zero Trust questions are about eliminating implicit trust.**
Exam scenarios will describe a network where "employees inside the office have full access" and ask what architecture change eliminates this risk. The answer is Zero Trust (specifically, eliminating implicit trust based on network location).

**Tip 3 — SASE vs ZTNA.**
ZTNA (Zero Trust Network Access) replaces VPN and is a *component* of SASE. If a question specifically asks about replacing VPN with identity-based, application-level remote access → ZTNA. If it's asking about the entire cloud security framework for a distributed org → SASE.

---

## PRACTICE TEST — 15 Questions

*Today's focus: Network Architecture (~9 questions) + Weak area review (~6 questions)*

---

**Q1.** A company's web servers are publicly accessible from the internet, while the internal database servers must never be directly reachable from the internet. What network architecture zone should the web servers be placed in?

A) Internal trusted network  
B) Screened subnet  
C) Air-gapped network  
D) VLAN trunk  

---

**Q2.** An organization wants to implement a security model where no user or device is trusted by default, even if they are already connected to the corporate network. Authentication and authorization must be verified continuously, not just at login. This best describes:

A) Defense in depth  
B) Network Access Control  
C) Zero Trust Architecture  
D) RADIUS authentication  

---

**Q3.** A company has 500 remote employees spread across the country. They want to eliminate their VPN infrastructure and instead provide secure, identity-based access to cloud applications without routing traffic back to headquarters. What solution BEST fits?

A) SD-WAN  
B) MPLS  
C) SASE  
D) IPSec tunnel  

---

**Q4.** A security analyst is designing a data center where virtual machines processing financial data must be isolated from VMs handling marketing content — even though both sets of VMs reside in the same VLAN. What control achieves this?

A) VLAN segmentation  
B) Air gap  
C) Microsegmentation  
D) 802.1X NAC  

---

**Q5.** A company is replacing its expensive MPLS WAN links connecting 20 branch offices with a solution that uses commodity internet connections but applies intelligent, policy-driven routing. This is BEST described as:

A) SASE  
B) SD-WAN  
C) ZTNA  
D) CASB  

---

**Q6.** After a breach, an investigation reveals attackers entered through a compromised web server and then moved laterally through the internal network unchallenged. Which architectural control would MOST directly have prevented the lateral movement?

A) Implementing a DMZ for web servers  
B) Deploying a SIEM for detection  
C) Network segmentation with internal firewall rules  
D) Enabling full-disk encryption on servers  

---

**Q7.** An endpoint connects to the corporate network. Before granting full network access, the system checks whether the device has the latest patches, active antivirus, and compliant firewall settings. Devices that fail are placed in a quarantine VLAN. This is BEST described as:

A) Zero Trust Architecture  
B) Network Access Control (NAC) with posture assessment  
C) SASE with ZTNA  
D) 802.1Q trunking  

---

**Q8.** Which Zero Trust component is responsible for *making* the access control decision (evaluating policy), while a separate component enforces it?

A) Identity Provider / Policy Enforcement Point  
B) Policy Decision Point / Policy Enforcement Point  
C) SIEM / SOAR  
D) CASB / SWG  

---

**Q9.** A security engineer is asked to design a network where the mail relay server must communicate with both the internet and internal mail servers, but no external host should ever reach the internal mail server directly. What is the BEST design?

A) Place both servers in the internal network with a firewall  
B) Place the mail relay in a screened subnet with firewall rules allowing relay-to-internal traffic only  
C) Place both servers in the DMZ  
D) Use a VPN tunnel from external hosts to the internal mail server  

---

**Q10.** *(Weak area review — Governance)* A company document states: "All passwords must be at least 12 characters and include one symbol." This is an example of:

A) A policy  
B) A guideline  
C) A standard  
D) A procedure  

---

**Q11.** *(Weak area review — Risk)* An organization calculates the following: Asset value = $200,000. Exposure factor = 25%. ARO = 2. What is the Annual Loss Expectancy (ALE)?

A) $50,000  
B) $100,000  
C) $400,000  
D) $25,000  

---

**Q12.** *(Weak area review — Compliance)* A healthcare organization must protect patient electronic health records and ensure that only authorized providers can access them. Which regulation applies MOST directly?

A) PCI DSS  
B) GDPR  
C) HIPAA  
D) SOX  

---

**Q13.** *(Weak area review — Deception tech)* A security team places a realistic-looking file labeled "employee_salaries_2026.xlsx" on a file server. The file contains no real data, but any access to it triggers an alert. This is BEST described as:

A) A honeypot  
B) A honeynet  
C) A honeyfile  
D) A canary token embedded in a live file  

---

**Q14.** *(Exam trap — similar terms)* An organization's security policy requires that employees can only access the data and systems specifically required to perform their defined job role — nothing more. Which principle does this BEST describe?

A) Separation of duties  
B) Need-to-know  
C) Least privilege  
D) Job rotation  

---

**Q15.** *(Exam trap — Zero Trust vs traditional)* A company's current architecture trusts all traffic originating from the internal corporate network without additional verification. A consultant recommends a model where access is granted per-application based on identity and device posture, with continuous session monitoring. The TRANSITION the consultant is recommending is from:

A) Defense in depth to layered security  
B) A perimeter-based model to Zero Trust  
C) NAC to 802.1X  
D) VPN to MPLS  

---

## Answer Key (for grading — do NOT look until done!)

<details>
<summary>🔒 ANSWERS — Click only after submitting yours</summary>

1. B
2. C
3. C
4. C
5. B
6. C
7. B
8. B
9. B
10. C
11. B
12. C
13. C
14. C
15. B

</details>

---

**Reply with your answers (e.g. 1-B, 2-C, 3-A...) and I'll grade you.**

*Score goal today: 12/15 (80%) — you're 10 days out, every point matters.*
