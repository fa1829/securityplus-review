# Day 14 of 22 — Secure Protocols: TLS 1.3, SSH, SFTP, DNSSEC, S/MIME, IPSec

**📅 June 21, 2026 | ⏳ 9 days until exam (June 30)**

---

## BRIEFING

### Why This Topic Matters
Secure protocols are tested **heavily** on SY0-701 — expect 5–8 questions. The exam loves swapping secure vs. insecure variants, asking which protocol does what, and testing port numbers. This is one of the easiest domains to gain quick points if you know the distinctions cold.

---

## KEY CONCEPTS

### TLS (Transport Layer Security)
- **TLS 1.3** is the current standard. Know it's **faster** (1-RTT handshake vs. TLS 1.2's 2-RTT) and **removed weak ciphers** (RC4, DES, MD5, SHA-1, RSA key exchange).
- TLS provides: **Confidentiality** (encryption), **Integrity** (MAC), **Authentication** (certificates).
- Replaced SSL — the exam still says "SSL/TLS" sometimes, but SSL itself is deprecated and insecure.
- **Port 443** = HTTPS (HTTP over TLS). **Port 80** = plain HTTP (no encryption).
- TLS uses **asymmetric** crypto for the handshake (key exchange), then switches to **symmetric** for bulk data. This is the hybrid model.
- **Forward secrecy** (Perfect Forward Secrecy / PFS): TLS 1.3 enforces PFS via ephemeral Diffie-Hellman. If the server's private key is later compromised, past sessions cannot be decrypted.

### SSH (Secure Shell)
- **Port 22**. Replaces Telnet (port 23 — unencrypted), rlogin, and rsh.
- Uses **asymmetric keys** for authentication (public/private key pair) and session establishment.
- Provides: encrypted remote access, tunneling, and port forwarding.
- **SFTP** (SSH File Transfer Protocol) — file transfer over SSH. **Port 22**. NOT the same as FTPS.
  - FTPS = FTP over TLS (port 990 or 21). SFTP = completely different protocol built on SSH.
  - Exam trap: SFTP ≠ FTPS. SFTP uses port 22; FTPS uses port 990.
- **SCP** (Secure Copy Protocol) also runs over SSH, port 22.

### FTPS vs SFTP — Memorize This Cold
| Feature | SFTP | FTPS |
|---|---|---|
| Based on | SSH | FTP + TLS/SSL |
| Port | 22 | 990 (implicit) / 21 (explicit) |
| Firewall-friendly | Yes (single port) | No (multiple ports) |
| Protocol family | SSH | FTP |

### DNSSEC (DNS Security Extensions)
- Adds **digital signatures** to DNS records to prevent **DNS spoofing / cache poisoning**.
- Does NOT encrypt DNS queries — it only **authenticates** them (integrity + authenticity, not confidentiality).
- If you want encrypted DNS, that's **DoH** (DNS over HTTPS, port 443) or **DoT** (DNS over TLS, port 853).
- **Exam trap**: DNSSEC ≠ encrypted DNS. It validates, not hides, DNS data.
- DNSSEC uses a **chain of trust** from root zone down to the domain.

### S/MIME (Secure/Multipurpose Internet Mail Extensions)
- Secures **email**: provides **encryption** and **digital signatures**.
- Requires a **digital certificate** (PKI-based) for each user.
- Provides:
  - **Confidentiality** — encrypts the message body
  - **Authentication** — proves who sent it
  - **Non-repudiation** — sender can't deny sending it (via digital signature)
  - **Integrity** — message wasn't altered in transit
- Comparison: **PGP** (Pretty Good Privacy) also secures email but uses a **web of trust** instead of PKI.

### IPSec (Internet Protocol Security)
- **Network-layer** (Layer 3) security protocol. Used in VPNs.
- Two modes:
  - **Transport Mode**: Encrypts only the **payload** (data). Headers are visible. Used for **end-to-end** between two hosts.
  - **Tunnel Mode**: Encrypts the **entire original packet** (headers + payload) and wraps it in a new IP header. Used for **site-to-site VPNs**.
- Two protocols:
  - **AH** (Authentication Header): Provides **integrity and authentication only** — NO encryption. Protocol 51.
  - **ESP** (Encapsulating Security Payload): Provides **encryption + integrity + authentication**. Protocol 50. **Most common in practice.**
- **IKE** (Internet Key Exchange) — used to establish the Security Association (SA) for IPSec. Uses **UDP port 500**.
- Exam tip: If you need encryption with IPSec, use **ESP**. AH is auth only.

---

## COMMON PORT NUMBERS — KNOW THESE

| Port | Protocol | Notes |
|---|---|---|
| 22 | SSH, SFTP, SCP | All three share port 22 |
| 23 | Telnet | Unencrypted — replaced by SSH |
| 25 | SMTP | Email sending (unencrypted) |
| 465/587 | SMTPS | SMTP over TLS |
| 53 | DNS | Unencrypted |
| 443 | HTTPS, DoH | HTTP over TLS; DNS over HTTPS |
| 853 | DoT | DNS over TLS |
| 990 | FTPS | FTP over TLS (implicit) |
| 500 | IKE | IPSec key exchange |
| 80 | HTTP | Unencrypted |

---

## MEMORY HOOKS & MNEMONICS

**SFTP vs FTPS**: "SFTP = SSH's child, FTPS = FTP's cousin who got a TLS makeover." Port 22 = SSH family. Port 990 = FTP family.

**IPSec modes**: "**T**ransport = **T**wo hosts talking. **Tu**nnel = **Tu**bes for networks." Tunnel wraps the whole packet.

**AH vs ESP**: "**AH** = **A**uth only, **H**ides nothing. **ESP** = **E**verything **S**ecure **P**lease." ESP is what you actually want.

**DNSSEC**: "DNSSEC **signs**, it doesn't **hide**." Authenticity only — no confidentiality.

**S/MIME**: "SMIME = **S**ecure **M**ail **I**n **M**y **E**mail" → encryption + signing + non-repudiation.

**TLS 1.3 PFS**: "1.3 = **P**rivate **F**orever **S**afe" — ephemeral keys mean old traffic stays safe even if keys leak.

---

## ⚠️ EXAM TIPS

**Tip 1 — "Secure file transfer" trap**: The exam will describe a scenario needing "secure file transfer." If the answer choices include both SFTP and FTPS, pick based on context clues. SFTP is SSH-based (port 22, firewall-friendly). FTPS requires TLS certs and multiple ports. If the scenario says "already using SSH infrastructure" → SFTP. If it says "legacy FTP with encryption added" → FTPS.

**Tip 2 — IPSec mode selection**: The exam phrases this as: "Company A wants to connect two office networks securely across the internet" → **Tunnel mode**. "A laptop user wants to encrypt traffic to a specific server" → **Transport mode**. Tunnel = network-to-network. Transport = host-to-host.

**Tip 3 — DNSSEC vs DoH/DoT**: "A company wants to prevent DNS cache poisoning" → **DNSSEC**. "A company wants to prevent ISPs from seeing DNS queries" → **DoH or DoT**. The distinction is authenticity vs. privacy.

---

## PRACTICE TEST — 15 Questions

**Instructions**: Answer all 15. Write your answers as "1-A, 2-C..." etc.

---

**Q1.** A company wants to ensure that DNS responses received by clients have not been tampered with by an attacker performing cache poisoning. Which technology should they implement?

- A) DoH (DNS over HTTPS)
- B) DNSSEC
- C) DoT (DNS over TLS)
- D) HTTPS

---

**Q2.** A security analyst needs to configure a VPN tunnel between two corporate offices across the internet. The entire original IP packet, including headers, must be protected. Which IPSec mode should be used?

- A) Transport mode with AH
- B) Tunnel mode with ESP
- C) Transport mode with ESP
- D) Tunnel mode with AH

---

**Q3.** An organization needs to allow employees to transfer files securely to a remote server. The security policy requires that only port 22 be used, and the firewall rules must be minimal. Which protocol meets this requirement?

- A) FTPS
- B) SCP
- C) SFTP
- D) Both B and C

---

**Q4.** A developer is reviewing legacy VPN configurations and notices IPSec is configured with AH only. What capability is MISSING from this configuration?

- A) Authentication
- B) Integrity
- C) Encryption
- D) Non-repudiation

---

**Q5.** A user receives an email with a digital signature using S/MIME. What security property does the digital signature provide that encryption alone does NOT?

- A) Confidentiality
- B) Availability
- C) Non-repudiation
- D) Forward secrecy

---

**Q6.** An organization wants to prevent ISP-level surveillance of employee DNS queries when working remotely. DNSSEC has already been implemented. What additional control is needed?

- A) DNSSEC is sufficient — it encrypts DNS traffic
- B) Implement DoH or DoT to encrypt DNS queries
- C) Switch to HTTPS for all DNS queries automatically
- D) Implement a SIEM to monitor DNS traffic

---

**Q7.** TLS 1.3 is preferred over TLS 1.2 for which of the following reasons? (Choose the BEST answer)

- A) TLS 1.3 supports RC4 cipher suites for compatibility
- B) TLS 1.3 requires more round trips for a faster handshake
- C) TLS 1.3 enforces Perfect Forward Secrecy and removes weak cipher suites
- D) TLS 1.3 replaces asymmetric encryption entirely with symmetric keys

---

**Q8.** A system administrator needs to remotely manage a Linux server securely. The previous administrator used Telnet. What should replace Telnet?

- A) RDP over port 3389
- B) SSH over port 22
- C) SFTP over port 22
- D) TLS over port 443

---

**Q9.** A company is migrating from plain FTP (port 21) to a secure file transfer solution. The new solution must use TLS/SSL encryption and is acceptable to use multiple ports. Which protocol is the BEST fit?

- A) SFTP
- B) SCP
- C) FTPS
- D) HTTPS

---

**Q10.** During a security audit, an analyst discovers that the organization's email system does not use digital certificates and has no way to verify sender identity or prevent message tampering. Which protocol addresses BOTH of these concerns?

- A) POP3S
- B) SMTPS
- C) S/MIME
- D) IMAP over TLS

---

**Q11.** An organization implements a control that ensures past encrypted sessions cannot be decrypted even if the server's private key is compromised in the future. This is an example of:

- A) Certificate pinning
- B) Perfect Forward Secrecy (PFS)
- C) Key escrow
- D) OCSP stapling

---

**Q12.** A security team is reviewing a governance document. It states: "All employees MUST use encrypted protocols for remote access; Telnet and FTP are prohibited." Based on your knowledge of governance hierarchy, what type of document is this?

- A) Guideline
- B) Procedure
- C) Standard
- D) Framework

---

**Q13.** A penetration tester is assessing a company and discovers that the IKE service is responding on UDP port 500. What does this indicate?

- A) The company uses SSL VPN
- B) The company uses IPSec VPN
- C) The company uses SSH tunneling
- D) The company uses a PPTP VPN

---

**Q14.** A security analyst finds that a user's false positive rate on an IDS is very high — legitimate traffic is being flagged as malicious. What is the PRIMARY risk of a high false positive rate?

- A) Real attacks will go undetected
- B) Analysts become desensitized and may ignore real alerts (alert fatigue)
- C) The IDS fails to capture network packets
- D) Confidentiality of traffic is compromised

---

**Q15.** A company sends a digitally signed and encrypted email using S/MIME. Which key is used to ENCRYPT the message, and which key is used to CREATE the digital signature?

- A) Encrypt: sender's public key | Sign: sender's private key
- B) Encrypt: recipient's public key | Sign: sender's private key
- C) Encrypt: recipient's private key | Sign: sender's public key
- D) Encrypt: sender's private key | Sign: recipient's public key

---

## SUBMIT YOUR ANSWERS

Reply with your answers in format: **1-A, 2-B, 3-C...** and I'll grade you instantly, explain every wrong answer, and estimate your updated domain scores.

---

*Day 14 of 22 | Exam: June 30, 2026 | Topic: Secure Protocols*
