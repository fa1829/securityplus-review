# Domain 1 — General Security Concepts (12%)

> ⚠️ = one of my historical weak spots (diagnostic D1 = 50%).

---

## 1.1 Compare and contrast various types of security controls

**Categories = WHO/WHERE implements it**

| Category | Examples |
|---|---|
| Technical | Firewall, encryption, ACL, MFA, EDR |
| Managerial | Policies, risk assessments, security planning |
| Operational | Guards, awareness training, change procedures (done by *people*) |
| Physical | Fences, locks, bollards, mantraps |

**Types = WHAT it does**

| Type | Purpose | Example |
|---|---|---|
| Preventive | Stop it | Firewall rule, lock, least privilege |
| Deterrent | Discourage it | Warning banner, visible camera, lighting |
| Detective | Find it | IDS, SIEM alert, log review, motion sensor |
| Corrective | Fix after | Restore backup, patch, quarantine |
| Compensating | Alternative when primary isn't possible | Isolate legacy box that can't be patched |
| Directive | Tell people what to do | Policy, "authorized personnel only" sign, AUP |

⚠️ One control can be **two types**: a visible camera is deterrent + detective. Exams usually ask for the *primary* purpose in the scenario.

---

## 1.2 Summarize fundamental security concepts

- **CIA**: Confidentiality (encryption, access control) · Integrity (hashing, signatures) · Availability (redundancy, backups).
- **Non-repudiation**: sender can't deny — **digital signature** (hash signed with sender's *private* key).
- **AAA**: Authentication (prove who) → Authorization (what you may do) → Accounting (log what you did). RADIUS/TACACS+ provide AAA.
  - Authenticating **systems**: certificates, device identity, 802.1X.
- **Authorization models**: covered in 4.6 (RBAC/ABAC/MAC/DAC/rule-based).
- **Gap analysis**: current state vs. desired state (e.g., vs. NIST CSF / ISO 27001) → remediation plan.
- **Zero Trust** — "never trust, always verify":
  - **Control plane**: Policy Engine (decides), Policy Administrator (enforces the decision / issues tokens), adaptive identity, threat scope reduction, policy-driven access control.
  - **Data plane**: implicit trust zones, subject/system, **Policy Enforcement Point (PEP)** — the gatekeeper in the traffic path.
- **Physical**: bollards (vehicles), access control vestibule / mantrap (tailgating), fencing, video surveillance, guards, access badges, lighting, sensors (infrared, pressure, microwave, ultrasonic).
- **Deception & disruption** ⚠️

| Tech | What it is | Memory hook |
|---|---|---|
| Honeypot | Fake **system** | "pot = place to visit" |
| Honeynet | Network of honeypots | "net = many" |
| Honeyfile | Fake **file** (passwords.xlsx) that alerts on open | "file = document" |
| Honeytoken | Fake **data/credential** (fake API key, fake DB record, canary email) | "token = credential/data" |

---

## 1.3 Change management and its security impact

- **Business process**: approval (CAB), ownership, stakeholders, **impact analysis**, test results, **backout plan**, maintenance window, SOP.
- **Technical implications**: allow/deny lists, restricted activities, downtime, service/application restarts, legacy apps, dependencies.
- **Documentation**: update diagrams, policies/procedures; **version control**.
- Exam trigger: "change caused outage, no way to roll back" → missing **backout plan**. "Who approves?" → **CAB**.

---

## 1.4 Appropriate cryptographic solutions

**PKI**
- Public key encrypts *to* you / verifies your signature. Private key decrypts / signs.
- **Key escrow** = third party holds a copy of keys (recovery/legal).
- CA → (Intermediate CA) → leaf cert = **chain of trust**. Root CA kept offline.
- **CSR** = request containing public key you send to CA.
- **Wildcard** `*.example.com` (one level); **SAN** = multiple names in one cert.
- **Self-signed** = no third-party trust; fine internally, warnings externally.
- Revocation: **CRL** (list, periodic download) vs **OCSP** (real-time query) vs **OCSP stapling** (server attaches signed OCSP response — faster, more private).

**Encryption levels**: full-disk (BitLocker/FileVault), partition, volume, file, database, record/field-level; transport (TLS, IPsec).

**Algorithms**

| Symmetric (shared key, fast, bulk) | Asymmetric (key pair, slow, key exchange/signing) | Hashing (one-way, integrity) |
|---|---|---|
| AES-128/256 (standard), 3DES (legacy), ChaCha20 | RSA, ECC (small keys — mobile/IoT), DH/ECDHE (key exchange only), DSA/ECDSA (signature only) | SHA-256/SHA-3 (good), MD5/SHA-1 (broken) |

- **Key length** ↑ → strength ↑. **Key stretching** (PBKDF2, bcrypt, Argon2) slows brute force.
- **Salt** = random value per password → defeats rainbow tables. **Pepper** = secret added server-side.
- **Perfect Forward Secrecy** = ephemeral keys (DHE/ECDHE): stolen server key can't decrypt past sessions.
- **Tools**: **TPM** (chip on motherboard; stores keys, measured boot), **HSM** (dedicated appliance for enterprise key mgmt), **KMS** (cloud key mgmt), **secure enclave** (isolated processor area).
- **Obfuscation**: **steganography** (hide data in image/audio), **tokenization** (replace PAN with token; vault maps back — PCI scope reduction), **data masking** (show `****1234`).
- **Blockchain** = distributed immutable ledger; **open public ledger**.
- **Digital signature** = integrity + authentication + non-repudiation. **HMAC** = integrity + authentication (shared key) but **no non-repudiation**.

### Quick traps
- "Provides confidentiality" → encryption. "Integrity" → hash. "Non-repudiation" → digital signature.
- "Revocation check is slow/privacy issue" → OCSP stapling.
- "Store keys in laptop hardware" → TPM; "enterprise crypto appliance" → HSM.
