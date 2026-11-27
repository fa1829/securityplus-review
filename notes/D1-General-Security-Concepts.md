# Domain 1 — General Security Concepts (12%)

[← Back to README](../README.md) · ⚠️ = one of my historical weak spots (diagnostic D1 = 50%)

Domain 1 is the vocabulary of the whole exam. It's only 12% of the questions, but controls, CIA, zero trust and crypto come back in every other domain, so mistakes here cost points everywhere.

---

<a id="obj-1-1"></a>
## 1.1 Compare and contrast various types of security controls

Every control gets described in two ways: its **category** (*who or what* carries it out) and its **type** (*what job* it does). Exam questions usually give a scenario and ask for one or the other, so read the question carefully to see which one it wants.

### Categories: who or what implements it

| Category | What it means | Examples |
|---|---|---|
| **Technical** (logical) | Enforced by hardware/software | Firewall rules, encryption, ACLs, MFA, EDR, DLP |
| **Managerial** (administrative) | Oversight and decisions by management; documents and plans | Policies, risk assessments, security planning, vendor reviews |
| **Operational** | Day-to-day work done **by people** | Guards on patrol, awareness training, change procedures, log reviews by staff |
| **Physical** | Protects the facility and hardware | Fences, locks, bollards, mantraps, lighting, cameras |

*Managerial vs operational trap:* writing the training **policy** is managerial. **Delivering** the training is operational.

### Types: what it does

| Type | Purpose | Examples | How to recognize it |
|---|---|---|---|
| **Preventive** | Stops the event happening | Firewall deny rule, door lock, least privilege, MFA | "blocks", "prevents", "stops" |
| **Deterrent** | Discourages the attempt but doesn't physically stop it | Warning banner, visible camera, "Guard dog" sign, lighting | Works through the attacker's psychology |
| **Detective** | Identifies that something happened or is happening | IDS, SIEM alert, audit log review, motion sensor | "alerts", "identifies", "logs" |
| **Corrective** | Limits damage and restores after the event | Restoring backups, patching after an exploit, quarantining malware | Acts **after** the incident |
| **Compensating** | An alternative when the primary control isn't feasible | Isolating an unpatchable legacy server; extra monitoring when separation of duties isn't possible | Words like "cannot", "legacy", "instead" |
| **Directive** | Tells people what to do or not do | Policies, AUP, "Authorized personnel only" signs, procedures | Relies on compliance |

⚠️ **A single control can have several types.** A visible camera both **deters** and **detects**. Answer for the purpose the scenario stresses. If the attacker "sees" it, choose deterrent. If it "records evidence", choose detective.

---

<a id="obj-1-2"></a>
## 1.2 Summarize fundamental security concepts

### CIA triad
- **Confidentiality** means only authorized people can read the data. Tools: encryption, access controls, MFA, data classification.
- **Integrity** means the data hasn't been changed without authorization. Tools: hashing, digital signatures, FIM, certificates.
- **Availability** means systems and data are there when needed. Tools: redundancy, RAID, load balancing, backups, DDoS protection, patching.

### Non-repudiation
The sender can't credibly deny sending something. You get it from a **digital signature**: the message is hashed and the hash is encrypted with the sender's **private key**. Only the sender holds that key, so only they could have produced the signature. A shared-key **HMAC** proves integrity but **not** non-repudiation, because both parties hold the key.

### AAA: Authentication, Authorization, Accounting
1. **Authentication** proves who you are (password, certificate, biometrics).
2. **Authorization** decides what you may do (permissions, roles).
3. **Accounting** records what you did (logs, session records), which supports audits and investigations.

**RADIUS** and **TACACS+** are the classic AAA servers. People authenticate with credentials. **Systems** authenticate with **certificates**, device identity, or 802.1X with EAP-TLS.

### Gap analysis
A gap analysis compares where you **are** (current controls) with where you **want to be** (a framework such as NIST CSF, ISO 27001 or CIS Controls, or a regulation). The output is a prioritized list of missing controls and a remediation plan. It's usually done before an audit or when building a security program.

### Zero Trust
The principle is "never trust, always verify." Being *inside* the network grants nothing, and every request is authenticated, authorized and continuously evaluated.

| Plane | Component | Role |
|---|---|---|
| **Control plane** (decisions) | **Policy Engine (PE)** | Decides allow or deny using identity, device posture, threat intel |
| | **Policy Administrator (PA)** | Carries out the decision: creates or tears down the session, issues tokens |
| | Adaptive identity | Adjusts trust based on context (location, device, behavior) |
| | Threat scope reduction | Limits what a compromised identity can reach |
| | Policy-driven access control | Access defined by policy, not network location |
| **Data plane** (traffic) | **Policy Enforcement Point (PEP)** | Gatekeeper in the traffic path that opens or closes the connection |
| | Subject/system | The user or device requesting access |
| | Implicit trust zones | Areas past the PEP; zero trust aims to make them as small as possible |

The decision flow: subject → **PEP** → asks **PA/PE** → allow or deny.

### Physical security
- **Bollards** stop vehicles. **Fencing** sets a perimeter and deters.
- **Access control vestibule (mantrap)** lets only one person through at a time and defeats **tailgating** and **piggybacking**.
- **Video surveillance**, **security guards**, **access badges** (often RFID, which can be cloned), **lighting** (deterrent).
- **Sensors**: **infrared** (body heat), **pressure** (weight on floor or mat), **microwave** (motion over a wide area), **ultrasonic** (sound-wave reflection).

### Deception and disruption ⚠️

| Tech | What it is | Typical use | Memory hook |
|---|---|---|---|
| **Honeypot** | A single fake **system** or service | Lure attackers and study their tools | "pot = a place to visit" |
| **Honeynet** | A **network** of honeypots | Watch lateral movement at scale | "net = many" |
| **Honeyfile** | A fake **document** (e.g., `passwords.xlsx`) that alerts when opened | Detect insiders or attackers browsing shares | "file = document" |
| **Honeytoken** | Fake **data or credential**: a dummy API key, fake DB record, canary email address | Detect leaks and credential use anywhere | "token = credential/data" |
| DNS sinkhole | Sends malicious domains to a controlled IP | Break C2 traffic and find infected hosts | — |

Any interaction with these is suspicious by definition, which is why they produce high-quality alerts with very few false positives.

---

<a id="obj-1-3"></a>
## 1.3 Explain the importance of change management processes and the impact to security

Uncontrolled changes are a top cause of outages and of security holes, such as a firewall rule left open "temporarily." Change management makes changes **planned, approved, tested, reversible and documented**.

### Business processes
- **Approval process**: usually a **Change Advisory Board (CAB)** reviews risk and approves or rejects.
- **Ownership**: one named person is accountable for the change.
- **Stakeholders**: everyone affected (business units, app owners, help desk).
- **Impact analysis**: what could break, what the security implications are, and the risk of *not* making the change.
- **Test results**: proof the change worked in a test or staging environment first.
- **Backout plan**: a documented way to **roll back** if it fails.
- **Maintenance window**: a scheduled low-impact time slot.
- **Standard operating procedure (SOP)**: repeatable steps for routine changes.

### Technical implications
- **Allow lists / deny lists** may need updating (new app, new IP).
- **Restricted activities**: what the implementer is and isn't allowed to touch.
- **Downtime**, **service restart**, **application restart**: plan for them and communicate them.
- **Legacy applications**: fragile, poorly documented, may not survive restarts or upgrades.
- **Dependencies**: changing one component (e.g., a TLS library) can break others.

### Documentation
- Update **diagrams**, **policies and procedures** and the CMDB after each change.
- **Version control** keeps the history of configs, code and IaC so you can compare and revert.

**Exam triggers:** "outage and no way to roll back" → **backout plan**. "Who approves?" → **CAB**. "Unexpected app broke" → **impact analysis / dependencies**.

---

<a id="obj-1-4"></a>
## 1.4 Explain the importance of using appropriate cryptographic solutions

### Public Key Infrastructure (PKI)
PKI is the system of CAs, certificates and policies that binds a **public key to an identity**.
- **Key pair**: the **public key** is shared and used to encrypt *to* the owner or to verify the owner's signatures. The **private key** is secret and used to decrypt or to sign.
- **Certificate Authority (CA)**: a trusted third party that signs certificates. The hierarchy is **Root CA → Intermediate CA → leaf certificate**, which forms the **chain of trust**. The root is kept **offline**, because a compromised root key breaks everything below it.
- **CSR (Certificate Signing Request)**: you generate a key pair and send the CSR (your public key plus identity details) to the CA. The private key never leaves you.
- **Certificate types**: **wildcard** (`*.example.com`, one subdomain level), **SAN** (several names in one cert), **self-signed** (no third-party trust; fine internally but browsers warn), code-signing, user and machine certs.
- **Key escrow**: a trusted third party holds copies of keys for recovery or legal access. It's convenient, but the escrow itself becomes a target.
- **Revocation**: cancelling a certificate before it expires, for example when the key is compromised.
  - **CRL**: a list of revoked serials published periodically. Simple, but can be stale and large.
  - **OCSP**: the client asks the CA's responder about one certificate in real time. Fresher, but adds latency and the CA learns which sites you visit.
  - **OCSP stapling**: the *server* fetches a signed OCSP response and attaches it to the TLS handshake. It's faster and more private, so it's the best answer when a question mentions both.

### Encryption at different levels
- **Full-disk (FDE)**: BitLocker, FileVault. Protects a lost or stolen device when it's powered off.
- **Partition / volume**: part of a disk.
- **File-level**: individual files (EFS, GPG).
- **Database**: Transparent Data Encryption (TDE) protects DB files at rest.
- **Record / field-level**: e.g., only the SSN column. Protects data even from DB admins and app users who query other fields.
- **Transport**: TLS, IPsec, SSH protect data in transit.

### Algorithm families

| | Symmetric | Asymmetric | Hashing |
|---|---|---|---|
| **Keys** | One shared secret key | Public/private pair | No key (or a key for HMAC) |
| **Speed** | Fast, used for bulk data | Slow | Fast |
| **Used for** | Encrypting data | Key exchange, digital signatures, encrypting small data | Integrity, password storage |
| **Examples** | **AES**-128/256 (standard), ChaCha20, 3DES (legacy), RC4 (broken) | **RSA** (2048+), **ECC** (small keys; mobile/IoT), **DH/ECDHE** (key exchange only), DSA/ECDSA (signatures only) | **SHA-256/384/512**, SHA-3; **MD5** and **SHA-1** are broken (collisions) |
| **Main problem** | Distributing the key securely | Performance | Collisions in weak algorithms |

**Hybrid in practice (TLS):** asymmetric crypto (ECDHE) agrees a session key, then symmetric crypto (AES-GCM) encrypts the traffic.

### Key strength and password protection
- **Key length**: longer keys mean a much larger keyspace and more resistance to brute force.
- **Key stretching** (**PBKDF2, bcrypt, scrypt, Argon2**) deliberately makes hashing slow so offline cracking is expensive.
- **Salt**: a unique random value added to each password before hashing. Two identical passwords then get different hashes, which **defeats rainbow tables**. Salts aren't secret.
- **Pepper**: a secret value added server-side and stored separately from the DB.
- **Perfect Forward Secrecy (PFS)**: uses **ephemeral** keys per session (DHE/ECDHE). A server private key stolen later **can't decrypt past recorded sessions**. TLS 1.3 requires it.
- **Key exchange**: securely agreeing a shared key over an insecure channel (Diffie-Hellman).

### Crypto tools
| Tool | What it is | Where it fits |
|---|---|---|
| **TPM** | Chip on the motherboard; stores keys, supports measured/secure boot, ties BitLocker to the device | Individual laptops and servers |
| **HSM** | Dedicated, tamper-resistant appliance or card for generating, storing and using keys at scale | CAs, banks, payment systems |
| **KMS** | Cloud key-management service (AWS KMS, Azure Key Vault) | Cloud workloads |
| **Secure enclave** | Isolated area of the processor for sensitive operations (e.g., Apple Secure Enclave, Intel SGX) | Biometrics, protecting data in use |

### Obfuscation
- **Steganography**: hides data inside other media (image pixels, audio). It conceals that a message exists at all, and isn't encryption.
- **Tokenization**: replaces sensitive data with a random **token**; only the secure **vault** maps it back. Commonly used to shrink **PCI DSS** scope.
- **Data masking**: shows part of the data or a realistic fake (`****-****-****-1234`, fake names in test DBs).

### Other concepts
- **Digital signature** gives integrity + authentication + **non-repudiation**.
- **Blockchain / open public ledger**: a distributed, append-only, tamper-evident record. Each block contains the previous block's hash.
- **Certificates** bind identity to a public key. Trust comes from the CA's signature.

### Quick traps
- Confidentiality → encryption. Integrity → hash. Non-repudiation → digital signature. Integrity + authentication with a shared key → HMAC.
- "Revocation checks are slow or leak privacy" → **OCSP stapling**.
- "Keys stored in laptop hardware" → **TPM**. "Enterprise crypto appliance" → **HSM**. "Cloud keys" → **KMS**.
- "Past sessions safe after key theft" → **PFS**.
- Encrypt **to** someone with **their public** key. **Sign** with **your private** key.
