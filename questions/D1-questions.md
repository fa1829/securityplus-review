# Domain 1 — General Security Concepts

60 questions (24 scenario, 36 concept). Answers are collapsed — click **Answer** to reveal.

### 1. `D1-001` · Obj 1.1 · MCQ

Which control category describes a firewall ACL?

- **A)** Physical
- **B)** Technical
- **C)** Managerial
- **D)** Operational

<details><summary>Answer</summary>

**B) Technical** — ACLs are implemented by technology, so the category is technical.

</details>

### 2. `D1-002` · Obj 1.1 · MCQ

A company's acceptable use policy is best classified as which control type?

- **A)** Corrective
- **B)** Compensating
- **C)** Detective
- **D)** Directive

<details><summary>Answer</summary>

**D) Directive** — Policies tell people what to do: directive (category managerial).

</details>

### 3. `D1-003` · Obj 1.1 · Scenario

A legacy SCADA server cannot be patched, so the team places it on an isolated VLAN with strict ACLs. What type of control is the VLAN isolation?

- **A)** Corrective
- **B)** Directive
- **C)** Deterrent
- **D)** Compensating

<details><summary>Answer</summary>

**D) Compensating** — It substitutes for the primary control (patching) that cannot be applied.

</details>

### 4. `D1-004` · Obj 1.1 · Scenario

After ransomware, the admin restores the file server from last night's backup. Which control type is the restore?

- **A)** Deterrent
- **B)** Preventive
- **C)** Detective
- **D)** Corrective

<details><summary>Answer</summary>

**D) Corrective** — Corrective controls fix or reduce damage after an incident.

</details>

### 5. `D1-005` · Obj 1.1 · MCQ

A sign reading "Premises under 24/7 video surveillance" is primarily which control type?

- **A)** Preventive
- **B)** Deterrent
- **C)** Detective
- **D)** Corrective

<details><summary>Answer</summary>

**B) Deterrent** — The sign discourages the attempt; it detects nothing by itself.

</details>

### 6. `D1-006` · Obj 1.1 · MCQ

Security guards performing patrols fall into which control category?

- **A)** Operational
- **B)** Technical
- **C)** Directive
- **D)** Managerial

<details><summary>Answer</summary>

**A) Operational** — Controls executed by people day to day are operational.

</details>

### 7. `D1-007` · Obj 1.1 · MCQ

A periodic risk assessment performed by management is which control category?

- **A)** Technical
- **B)** Physical
- **C)** Operational
- **D)** Managerial

<details><summary>Answer</summary>

**D) Managerial** — Risk assessments are administrative/managerial oversight.

</details>

### 8. `D1-008` · Obj 1.1 · Scenario

An IDS raises an alert when it sees a known exploit signature but does not block it. What control type is this?

- **A)** Preventive
- **B)** Compensating
- **C)** Corrective
- **D)** Detective

<details><summary>Answer</summary>

**D) Detective** — IDS identifies and alerts; IPS would be preventive.

</details>

### 9. `D1-009` · Obj 1.1 · MCQ

Bollards in front of a data center entrance are best described as:

- **A)** Operational deterrent
- **B)** Managerial directive
- **C)** Technical detective
- **D)** Physical preventive

<details><summary>Answer</summary>

**D) Physical preventive** — Bollards physically stop vehicles.

</details>

### 10. `D1-010` · Obj 1.1 · Scenario

Auditors find that two-person approval cannot be implemented on a small team, so management adds a weekly log review of all wire transfers by an outside accountant. This is a:

- **A)** Directive control
- **B)** Compensating control
- **C)** Preventive control
- **D)** Deterrent control

<details><summary>Answer</summary>

**B) Compensating control** — An alternative control addressing the same risk when the primary is infeasible.

</details>

### 11. `D1-011` · Obj 1.2 · MCQ

Which mechanism provides non-repudiation for an email?

- **A)** Digital signature with the sender's private key
- **B)** TLS between mail servers
- **C)** Encryption with the recipient's public key
- **D)** Hash of the message

<details><summary>Answer</summary>

**A) Digital signature with the sender's private key** — Only a private-key signature binds the message to one sender.

</details>

### 12. `D1-012` · Obj 1.2 · MCQ

In AAA, which component records what a user did after logging in?

- **A)** Attestation
- **B)** Authorization
- **C)** Accounting
- **D)** Authentication

<details><summary>Answer</summary>

**C) Accounting** — Accounting tracks and logs activity.

</details>

### 13. `D1-013` · Obj 1.2 · Scenario

A firm compares its current controls against NIST CSF to find what is missing before an audit. This activity is a:

- **A)** Tabletop exercise
- **B)** Gap analysis
- **C)** Penetration test
- **D)** Business impact analysis

<details><summary>Answer</summary>

**B) Gap analysis** — Gap analysis measures current state against a target framework.

</details>

### 14. `D1-014` · Obj 1.2 · MCQ

In a zero trust architecture, which component makes the access decision?

- **A)** Policy Enforcement Point
- **B)** Implicit trust zone
- **C)** Policy Engine
- **D)** Subject

<details><summary>Answer</summary>

**C) Policy Engine** — The Policy Engine decides; the Policy Administrator relays; the PEP enforces.

</details>

### 15. `D1-015` · Obj 1.2 · MCQ

In zero trust, the gateway in the data path that allows or blocks a session is the:

- **A)** Policy Administrator
- **B)** Policy Enforcement Point
- **C)** Control plane
- **D)** Policy Engine

<details><summary>Answer</summary>

**B) Policy Enforcement Point** — PEP sits in the data plane enforcing decisions.

</details>

### 16. `D1-016` · Obj 1.2 · Scenario

An attacker follows an employee through a secure door before it closes. Which physical control best prevents this?

- **A)** Bollards
- **B)** Badge reader alone
- **C)** Access control vestibule
- **D)** Security lighting

<details><summary>Answer</summary>

**C) Access control vestibule** — A vestibule (mantrap) allows only one person through at a time.

</details>

### 17. `D1-017` · Obj 1.2 · Scenario

The SOC places a file named Payroll_2026_FINAL.xlsx on a share; any access triggers an alert. This is a:

- **A)** Honeytoken
- **B)** Honeyfile
- **C)** Honeynet
- **D)** Honeypot

<details><summary>Answer</summary>

**B) Honeyfile** — A decoy document that alerts on access is a honeyfile.

</details>

### 18. `D1-018` · Obj 1.2 · Scenario

Developers embed a fake AWS access key in a private repo; if it is ever used, an alert fires. This is a:

- **A)** Honeyfile
- **B)** Sinkhole
- **C)** Honeypot
- **D)** Honeytoken

<details><summary>Answer</summary>

**D) Honeytoken** — A fake credential or data element is a honeytoken.

</details>

### 19. `D1-019` · Obj 1.2 · MCQ

A network of several decoy servers designed to study attacker behavior is a:

- **A)** Honeypot
- **B)** Honeynet
- **C)** DMZ
- **D)** Honeyfile

<details><summary>Answer</summary>

**B) Honeynet** — Multiple honeypots together form a honeynet.

</details>

### 20. `D1-020` · Obj 1.2 · Scenario

Researchers deploy a single fake SSH server on the internet to capture attacker commands. This is a:

- **A)** Jump server
- **B)** Honeytoken
- **C)** Honeypot
- **D)** Honeynet

<details><summary>Answer</summary>

**C) Honeypot** — One decoy system is a honeypot.

</details>

### 21. `D1-021` · Obj 1.2 · MCQ

Which CIA element is primarily supported by redundant power supplies and RAID?

- **A)** Confidentiality
- **B)** Availability
- **C)** Non-repudiation
- **D)** Integrity

<details><summary>Answer</summary>

**B) Availability** — Redundancy keeps services available.

</details>

### 22. `D1-022` · Obj 1.2 · MCQ

Which CIA element does hashing primarily protect?

- **A)** Integrity
- **B)** Availability
- **C)** Authentication
- **D)** Confidentiality

<details><summary>Answer</summary>

**A) Integrity** — A changed hash reveals modified data.

</details>

### 23. `D1-023` · Obj 1.2 · MCQ

Authenticating a server to a client is most commonly done with:

- **A)** A shared password
- **B)** A digital certificate
- **C)** A CAPTCHA
- **D)** A security question

<details><summary>Answer</summary>

**B) A digital certificate** — Systems prove identity with certificates.

</details>

### 24. `D1-024` · Obj 1.2 · Scenario

A motion-activated camera sensor that relies on detecting body heat is using which sensor type?

- **A)** Ultrasonic
- **B)** Microwave
- **C)** Infrared
- **D)** Pressure

<details><summary>Answer</summary>

**C) Infrared** — Infrared detects heat signatures.

</details>

### 25. `D1-025` · Obj 1.3 · Scenario

A firewall change caused an outage and the team had no documented way to return to the previous config. What was missing?

- **A)** Stakeholder list
- **B)** Impact analysis
- **C)** Backout plan
- **D)** Maintenance window

<details><summary>Answer</summary>

**C) Backout plan** — A backout (rollback) plan defines how to reverse a failed change.

</details>

### 26. `D1-026` · Obj 1.3 · MCQ

Which group typically approves changes in a formal change management process?

- **A)** Change Advisory Board
- **B)** Incident response team
- **C)** Data custodians
- **D)** Help desk

<details><summary>Answer</summary>

**A) Change Advisory Board** — The CAB reviews and approves changes.

</details>

### 27. `D1-027` · Obj 1.3 · Scenario

Before applying a database patch, the admin documents which applications depend on the DB and could be affected. This is part of:

- **A)** Allow listing
- **B)** Backout planning
- **C)** Version control
- **D)** Impact analysis

<details><summary>Answer</summary>

**D) Impact analysis** — Impact analysis evaluates effects of the change.

</details>

### 28. `D1-028` · Obj 1.3 · MCQ

Scheduling a change for Sunday 2 AM to minimize business disruption uses a:

- **A)** Backout plan
- **B)** Legal hold
- **C)** Maintenance window
- **D)** Change freeze

<details><summary>Answer</summary>

**C) Maintenance window** — Maintenance windows limit impact on operations.

</details>

### 29. `D1-029` · Obj 1.3 · Scenario

After a change is completed, network diagrams and runbooks are not updated, leading to confusion in a later incident. Which change management element was skipped?

- **A)** Approval
- **B)** Test results
- **C)** Ownership
- **D)** Documentation updates

<details><summary>Answer</summary>

**D) Documentation updates** — Documentation must be updated after changes.

</details>

### 30. `D1-030` · Obj 1.3 · MCQ

Tracking every revision of configuration files so changes can be compared and reverted is:

- **A)** Version control
- **B)** Change approval
- **C)** Asset tagging
- **D)** Allow listing

<details><summary>Answer</summary>

**A) Version control** — Version control preserves history of changes.

</details>

### 31. `D1-031` · Obj 1.3 · Scenario

A change requires restarting a legacy service that has not been restarted in years. What should be considered most?

- **A)** Risk transference
- **B)** Data sovereignty
- **C)** Key escrow
- **D)** Dependencies and potential downtime

<details><summary>Answer</summary>

**D) Dependencies and potential downtime** — Technical implications include restarts, downtime and legacy dependencies.

</details>

### 32. `D1-032` · Obj 1.4 · MCQ

Which algorithm is symmetric?

- **A)** AES
- **B)** RSA
- **C)** Diffie-Hellman
- **D)** ECC

<details><summary>Answer</summary>

**A) AES** — AES uses one shared key.

</details>

### 33. `D1-033` · Obj 1.4 · MCQ

Diffie-Hellman is used for:

- **A)** Key exchange
- **B)** Hashing
- **C)** Bulk encryption
- **D)** Digital signatures only

<details><summary>Answer</summary>

**A) Key exchange** — DH establishes a shared secret; it does not encrypt data itself.

</details>

### 34. `D1-034` · Obj 1.4 · MCQ

Which is best suited for encryption on low-power IoT devices?

- **A)** ECC
- **B)** RSA-4096
- **C)** MD5
- **D)** 3DES

<details><summary>Answer</summary>

**A) ECC** — ECC gives equivalent strength with much smaller keys.

</details>

### 35. `D1-035` · Obj 1.4 · Scenario

Users report certificate revocation checks slow page loads and the privacy team dislikes clients contacting the CA. Best fix?

- **A)** Self-signed certificates
- **B)** Larger CRL
- **C)** Wildcard certificate
- **D)** OCSP stapling

<details><summary>Answer</summary>

**D) OCSP stapling** — The server attaches a signed OCSP response, removing client-to-CA queries.

</details>

### 36. `D1-036` · Obj 1.4 · MCQ

A file listing revoked certificate serial numbers published periodically by a CA is a:

- **A)** CRL
- **B)** Root certificate
- **C)** CSR
- **D)** OCSP responder

<details><summary>Answer</summary>

**A) CRL** — Certificate Revocation List.

</details>

### 37. `D1-037` · Obj 1.4 · MCQ

What do you send to a CA to obtain a certificate?

- **A)** Certificate signing request
- **B)** Private key
- **C)** CRL
- **D)** Key escrow agreement

<details><summary>Answer</summary>

**A) Certificate signing request** — The CSR contains your public key and identity info; the private key never leaves you.

</details>

### 38. `D1-038` · Obj 1.4 · Scenario

A company needs one certificate for www, mail and api subdomains of example.com. Cheapest single option?

- **A)** Code-signing certificate
- **B)** Wildcard certificate
- **C)** Separate EV certificates
- **D)** Self-signed root

<details><summary>Answer</summary>

**B) Wildcard certificate** — *.example.com covers one level of subdomains (a SAN cert would also work).

</details>

### 39. `D1-039` · Obj 1.4 · MCQ

Which hardware stores keys on a laptop motherboard and supports measured boot?

- **A)** Secure enclave on a server
- **B)** TPM
- **C)** HSM
- **D)** KMS

<details><summary>Answer</summary>

**B) TPM** — TPM is the chip built into the device.

</details>

### 40. `D1-040` · Obj 1.4 · Scenario

A bank needs a dedicated, tamper-resistant appliance to generate and store thousands of keys for its payment systems. Best choice?

- **A)** Password vault
- **B)** TPM
- **C)** HSM
- **D)** USB token

<details><summary>Answer</summary>

**C) HSM** — HSMs are enterprise key-management appliances.

</details>

### 41. `D1-041` · Obj 1.4 · MCQ

Adding a unique random value to each password before hashing defends primarily against:

- **A)** Rainbow table attacks
- **B)** Downgrade attacks
- **C)** Phishing
- **D)** Replay attacks

<details><summary>Answer</summary>

**A) Rainbow table attacks** — Salts make precomputed tables useless.

</details>

### 42. `D1-042` · Obj 1.4 · MCQ

bcrypt, PBKDF2 and Argon2 are examples of:

- **A)** Key stretching
- **B)** Symmetric ciphers
- **C)** Steganography
- **D)** Key exchange

<details><summary>Answer</summary>

**A) Key stretching** — They deliberately slow hashing to resist brute force.

</details>

### 43. `D1-043` · Obj 1.4 · Scenario

A merchant replaces stored card numbers with random values mapped in a secure vault to reduce PCI scope. This is:

- **A)** Tokenization
- **B)** Hashing
- **C)** Steganography
- **D)** Masking

<details><summary>Answer</summary>

**A) Tokenization** — Tokenization substitutes data with a token; the vault maps it back.

</details>

### 44. `D1-044` · Obj 1.4 · Scenario

A help desk screen shows only the last four digits of a customer's card number. This is:

- **A)** Encryption
- **B)** Tokenization
- **C)** Obfuscation via steganography
- **D)** Data masking

<details><summary>Answer</summary>

**D) Data masking** — Masking hides part of the data on display.

</details>

### 45. `D1-045` · Obj 1.4 · MCQ

Hiding a message inside the pixels of an image is:

- **A)** Masking
- **B)** Steganography
- **C)** Tokenization
- **D)** Hashing

<details><summary>Answer</summary>

**B) Steganography** — Steganography conceals the existence of data.

</details>

### 46. `D1-046` · Obj 1.4 · MCQ

Which provides integrity and authentication but NOT non-repudiation?

- **A)** ECDSA
- **B)** Digital signature
- **C)** RSA signature
- **D)** HMAC

<details><summary>Answer</summary>

**D) HMAC** — HMAC uses a shared key, so either party could have created it.

</details>

### 47. `D1-047` · Obj 1.4 · Scenario

An attacker steals a web server's private key and cannot decrypt previously recorded TLS sessions. What property made this so?

- **A)** Key escrow
- **B)** Perfect forward secrecy
- **C)** OCSP stapling
- **D)** Certificate pinning

<details><summary>Answer</summary>

**B) Perfect forward secrecy** — Ephemeral keys (ECDHE) protect past sessions.

</details>

### 48. `D1-048` · Obj 1.4 · MCQ

Which hashing algorithm is considered broken due to collisions?

- **A)** SHA-256
- **B)** SHA-3
- **C)** MD5
- **D)** SHA-512

<details><summary>Answer</summary>

**C) MD5** — MD5 (and SHA-1) have practical collisions.

</details>

### 49. `D1-049` · Obj 1.4 · MCQ

Third-party storage of encryption keys for recovery is called:

- **A)** Key exchange
- **B)** Key stretching
- **C)** Key rotation
- **D)** Key escrow

<details><summary>Answer</summary>

**D) Key escrow** — Escrow holds a copy of keys.

</details>

### 50. `D1-050` · Obj 1.4 · MCQ

Which encrypts the entire drive including the OS?

- **A)** File-level encryption
- **B)** Full-disk encryption
- **C)** Record-level encryption
- **D)** Transport encryption

<details><summary>Answer</summary>

**B) Full-disk encryption** — FDE (BitLocker, FileVault) covers the whole volume.

</details>

### 51. `D1-051` · Obj 1.4 · Scenario

A DBA must encrypt only the SSN column in a customer table. Best scope?

- **A)** Transport encryption
- **B)** Volume encryption
- **C)** Full-disk encryption
- **D)** Field/record-level encryption

<details><summary>Answer</summary>

**D) Field/record-level encryption** — Granular encryption protects specific fields even from DB users.

</details>

### 52. `D1-052` · Obj 1.4 · MCQ

A distributed, append-only ledger that is tamper-evident is a:

- **A)** CRL
- **B)** Blockchain
- **C)** Key vault
- **D)** Certificate chain

<details><summary>Answer</summary>

**B) Blockchain** — Blockchain is an open public ledger.

</details>

### 53. `D1-053` · Obj 1.4 · MCQ

Why is a root CA often kept offline?

- **A)** To support wildcards
- **B)** To reduce certificate cost
- **C)** To protect its private key from compromise
- **D)** To speed up OCSP

<details><summary>Answer</summary>

**C) To protect its private key from compromise** — If the root key is compromised, the whole chain of trust fails.

</details>

### 54. `D1-054` · Obj 1.4 · Scenario

Internal test servers use certificates the company generated itself, and browsers show warnings. These certificates are:

- **A)** Extended validation
- **B)** Self-signed
- **C)** Wildcard
- **D)** Revoked

<details><summary>Answer</summary>

**B) Self-signed** — Self-signed certs aren't trusted by public browsers by default.

</details>

### 55. `D1-055` · Obj 1.4 · MCQ

In asymmetric encryption, to send Alice a confidential message you encrypt with:

- **A)** Alice's public key
- **B)** Alice's private key
- **C)** A shared symmetric key from a CRL
- **D)** Your private key

<details><summary>Answer</summary>

**A) Alice's public key** — Only Alice's private key can decrypt it.

</details>

### 56. `D1-056` · Obj 1.4 · MCQ

To digitally sign a document, the sender uses:

- **A)** The CA's public key
- **B)** The recipient's public key
- **C)** Their own public key
- **D)** Their own private key

<details><summary>Answer</summary>

**D) Their own private key** — Others verify with the sender's public key.

</details>

### 57. `D1-057` · Obj 1.4 · MCQ

Which cloud service manages encryption keys for customer resources?

- **A)** SCAP
- **B)** KMS
- **C)** TPM
- **D)** CRL

<details><summary>Answer</summary>

**B) KMS** — Key Management Service (e.g., AWS KMS).

</details>

### 58. `D1-058` · Obj 1.4 · Scenario

A mobile platform isolates biometric data in a separate processor area inaccessible to the main OS. This is a:

- **A)** HSM
- **B)** Key escrow
- **C)** Secure enclave
- **D)** TPM attestation server

<details><summary>Answer</summary>

**C) Secure enclave** — Secure enclaves isolate sensitive processing.

</details>

### 59. `D1-059` · Obj 1.4 · MCQ

Increasing key length from 128 to 256 bits generally:

- **A)** Reduces encryption strength
- **B)** Makes hashing reversible
- **C)** Increases resistance to brute force
- **D)** Removes the need for key exchange

<details><summary>Answer</summary>

**C) Increases resistance to brute force** — Longer keys exponentially increase keyspace.

</details>

### 60. `D1-060` · Obj 1.2 · Scenario

A visitor badge, sign-in log, and escort requirement are used at a data center. Which goal do these mainly serve?

- **A)** Network segmentation
- **B)** Controlling and recording physical access
- **C)** Ensuring data integrity
- **D)** Providing non-repudiation of email

<details><summary>Answer</summary>

**B) Controlling and recording physical access** — They are physical access controls with accountability.

</details>
