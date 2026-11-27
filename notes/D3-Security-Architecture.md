# Domain 3 — Security Architecture (18%)

---

## 3.1 Security implications of architecture models

**Cloud responsibility matrix (shared responsibility)**
| Model | Provider manages | Customer manages |
|---|---|---|
| IaaS | Hardware, hypervisor, network | OS, patches, apps, data, IAM |
| PaaS | + OS, runtime | Apps, data, IAM |
| SaaS | Almost everything | **Data, users/access, configuration** |
Customer is *always* responsible for data and identities.

- **Hybrid** cloud, **third-party vendors**, **IaC** (repeatable, scan templates for misconfig), **serverless** (no OS to patch; focus on function permissions), **microservices** (API security), **SDN** (control plane separated from data plane).
- **On-prem vs cloud**, **centralized vs decentralized**, **containerization** (shared kernel — weaker isolation than VMs), **virtualization**, **IoT**, **ICS/SCADA** (availability first; air-gap, segmentation), **RTOS**, **embedded systems**, **high availability**.
- Considerations: availability, resilience, cost, responsiveness, scalability, ease of deployment, risk transference, ease of recovery, patch availability, inability to patch, power, compute.

---

## 3.2 Secure enterprise infrastructure (scenario)

- **Device placement**, **security zones** (trusted/untrusted/**screened subnet = DMZ**), attack surface, connectivity.
- **Failure modes**: **fail-open** (traffic passes — favours availability) vs **fail-closed** (traffic blocked — favours security).
- **Active vs passive** (IPS inline/active vs IDS tap/passive); **inline vs tap/monitor**.
- **Network appliances**: jump server (bastion for admin), **proxy** (forward = clients out; reverse = protects servers), IDS/IPS, load balancer, sensors.
- **Port security**: **802.1X** (supplicant → authenticator/switch → RADIUS server), **EAP**.
- **Firewall types**: **WAF** (layer 7, HTTP — SQLi/XSS), **UTM** (all-in-one, SMB), **NGFW** (app-aware, layer 7), layer 4 vs layer 7.
- **Secure comms**: **VPN** (site-to-site / remote access), **IPsec** (AH = integrity only; **ESP** = encryption + integrity; tunnel vs transport mode), **TLS**, **SD-WAN**, **SASE** (cloud-delivered networking + security: SWG, CASB, ZTNA, FWaaS).
- Selection: cost, compliance, ease of mgmt.

---

## 3.3 Concepts and strategies to protect data

- **Data types**: regulated, trade secret, intellectual property, legal, financial, human/non-human readable.
- **Classifications**: sensitive, confidential, public, restricted, private, critical.
- **Data states**: **at rest** (FDE, DB encryption), **in transit** (TLS, IPsec, VPN), **in use** (secure enclave, memory protection).
- **Data sovereignty** = subject to laws of the country where stored; **geolocation** restrictions.
- **Methods**: geographic restrictions, **encryption**, **hashing**, **masking**, **tokenization**, **obfuscation**, **segmentation**, **permission restrictions**.

---

## 3.4 Resilience and recovery

- **High availability**: load balancing (active/active) vs clustering (active/passive failover).
- **Site considerations**
| Site | Ready time | Cost |
|---|---|---|
| Hot | Minutes–hours; live equipment + data | $$$ |
| Warm | Hours–days; equipment, some data | $$ |
| Cold | Days–weeks; space + power only | $ |
- **Geographic dispersion**, **platform diversity** (multi-vendor), **multi-cloud**, **COOP** (continuity of operations).
- **Capacity planning**: people, technology, infrastructure.
- **Testing**: **tabletop** (discussion), **fail over**, **simulation**, **parallel processing** (run backup alongside primary).
- **Backups**: onsite/offsite, frequency, encryption, **snapshots**, recovery, **replication** (near real-time; also copies corruption!), **journaling**.
- **Power**: generators (long-term), **UPS** (short-term bridge until generator).

**Backup types (classic)**: Full · Incremental (since last *any* backup — fast backup, slow restore: full + all incrementals) · Differential (since last *full* — restore = full + latest differential).

### Quick traps
- SaaS breach via weak user passwords → **customer** responsibility.
- Firewall failure must keep hospital traffic flowing → **fail-open**.
- Protect web app from SQLi → **WAF** (not a generic NGFW answer if WAF is listed).
- Replication alone ≠ backup — ransomware gets replicated too.
