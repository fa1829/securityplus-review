# Security Engineer Interview Prep

[← Back to README](../README.md)

Model answers to the technical questions that keep coming up in security engineer, SOC analyst and cloud security interviews. There are diagrams wherever a picture explains something faster than words.

> **Where the questions come from.** The topic list was inspired by Saed's post [*If I Were Starting Over as a Security Engineer in 2026*](https://secengweekly.substack.com/p/if-i-were-starting-over-as-a-security) (The Engineering Club – Security Edition, Nov 2025), which collects 90+ common interview questions. Read the original for his framing and advice. Here the questions are **regrouped under my own headings and reworded**, overlapping ones are merged, and **every answer and diagram is my own**. The [coverage map](#coverage-map) at the end shows which original question number each answer covers.

## How to use this

- **Answer out loud first**, then compare with the model answer. Interviewers grade reasoning more than recall.
- Most answers start with the **short version** (what you say in the first 15 seconds), followed by the **depth** you add when they ask "and then?".
- ⚠️ **Traps** are the mistakes interviewers are listening for.
- 🔗 links point to this repo's Security+ notes where the topic is covered in more detail.
- Questions about *your* experience (home lab, CTFs, automation) get an answer **structure**, not a made-up story. Fill them in with real examples.

### A structure that works for almost any "how does X work" question

1. **Purpose**: what problem does it solve?
2. **Mechanism**: the steps, ideally drawn.
3. **Security properties**: what it guarantees and what it doesn't.
4. **Failure modes**: how it gets attacked or misconfigured.
5. **What I'd do**: the control or design choice you'd make.

---

## Contents

1. [Networking fundamentals](#1-networking-fundamentals)
2. [Cryptography, PKI and TLS](#2-cryptography-pki-and-tls)
3. [Identity, sessions and access](#3-identity-sessions-and-access)
4. [Network defense](#4-network-defense)
5. [Systems, hardening and incident handling](#5-systems-hardening-and-incident-handling)
6. [Web and application security](#6-web-and-application-security)
7. [Databases and data protection](#7-databases-and-data-protection)
8. [Tools, traffic analysis and forensics](#8-tools-traffic-analysis-and-forensics)
9. [Cloud, DevSecOps and code review](#9-cloud-devsecops-and-code-review)
10. [Governance, risk and compliance](#10-governance-risk-and-compliance)
11. [Your experience (behavioral-technical)](#11-your-experience-behavioral-technical)
12. [Coverage map](#coverage-map)

---

## 1. Networking fundamentals

### 1.1 Walk me through the OSI model and what each layer adds to a packet

**One line:** seven layers, from physical bits up to the application. On the way down each layer wraps the data in its own header (encapsulation); on the way up the receiver strips them off.

| # | Layer | Unit | What gets added | Examples | Attacks that live here |
|---|---|---|---|---|---|
| 7 | Application | Data | App protocol content | HTTP, DNS, SMTP | SQLi, XSS, phishing |
| 6 | Presentation | Data | Encoding, compression, encryption | TLS (roughly), JPEG | SSL stripping, downgrade |
| 5 | Session | Data | Session setup and teardown | RPC, NetBIOS sessions | Session hijacking |
| 4 | Transport | **Segment / datagram** | **Source and destination ports**, sequence numbers, flags | TCP, UDP | SYN flood, port scanning |
| 3 | Network | **Packet** | **Source and destination IP**, TTL | IP, ICMP, IPsec | IP spoofing, routing attacks |
| 2 | Data link | **Frame** | **Source and destination MAC**, plus an FCS trailer | Ethernet, 802.11, ARP | ARP poisoning, MAC flooding, VLAN hopping |
| 1 | Physical | Bits | Signals on the medium | Cable, radio | Tapping, jamming |

```mermaid
flowchart LR
    A["Data<br/>(HTTP request)"] --> B["TCP header + data<br/>= segment"]
    B --> C["IP header + segment<br/>= packet"]
    C --> D["Ethernet header + packet + FCS<br/>= frame"]
    D --> E["Bits on the wire"]
```

⚠️ **Trap:** saying TCP/IP and OSI are the same. TCP/IP has 4 layers (Link, Internet, Transport, Application), and OSI is the teaching model. Know how they map.

### 1.2 Explain TCP/IP concepts

- **IP** delivers packets on a best-effort basis between addresses. It has no reliability of its own.
- **TCP** adds reliability on top: connection setup, sequence and acknowledgement numbers, retransmission, flow control (window) and congestion control.
- **Ports** identify the application. A socket is IP + port + protocol.
- **Routing** sends traffic to the next hop based on the destination network. **Subnetting** decides what's "local" and what goes to the gateway.
- **Supporting protocols:** ARP (IP → MAC on the local link), DNS (name → IP), DHCP (address assignment), ICMP (errors, ping, traceroute).

### 1.3 TCP vs UDP. Which is more secure?

| | TCP | UDP |
|---|---|---|
| Connection | Handshake, stateful | Connectionless |
| Reliability | Ordered, retransmits | None, fire and forget |
| Overhead | Higher | Lower |
| Uses | Web, SSH, email, file transfer | DNS queries, VoIP, video, DHCP, SNMP |

**On security:** *neither protocol is secure by itself*. Neither encrypts or authenticates. TCP's handshake makes **source spoofing harder** (the attacker has to see the SYN-ACK to finish the connection), which is why UDP gets abused for **reflection and amplification DDoS** (DNS, NTP, memcached). Security comes from what you put on top: TLS over TCP, DTLS or QUIC over UDP.

⚠️ **Trap:** answering "TCP is more secure because it's reliable." Reliability isn't security.

### 1.4 The TCP three-way handshake and what SYN/ACK means

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: SYN (seq = x)
    Note right of S: Server allocates state<br/>(half-open connection)
    S->>C: SYN-ACK (seq = y, ack = x+1)
    C->>S: ACK (ack = y+1)
    Note over C,S: Connection ESTABLISHED, data flows
    C->>S: FIN
    S->>C: ACK + FIN
    C->>S: ACK (teardown)
```

- **SYN** = "I want to connect, and here's my starting sequence number." **SYN-ACK** = "I acknowledge yours (x+1), and here's mine." **ACK** = "Acknowledged."
- Random initial sequence numbers make it hard to inject spoofed packets into the session.
- **Attack link:** a **SYN flood** sends many SYNs and never answers the SYN-ACK, which fills the server's half-open connection table. Mitigations: **SYN cookies** (the server keeps no state until the final ACK), rate limiting, upstream DDoS scrubbing.
- **Scanning link:** `nmap -sS` relies on this handshake (see [8.1](#81-nmap--ss-vs--st)).

### 1.5 Is ARP TCP or UDP?

**Neither.** ARP sits directly on Layer 2 (EtherType `0x0806`). It has no IP header, so it has no TCP or UDP either. It maps an IP address to a MAC address on the local segment.

**Security angle:** ARP has **no authentication**. Any host can send a gratuitous ARP reply claiming to be the gateway (**ARP poisoning**), which puts it on-path. Defenses: **Dynamic ARP Inspection** with DHCP snooping on switches, static ARP entries for critical hosts, and encrypting traffic so being on-path gains nothing.

### 1.6 How does a packet get between two hosts on the same network? And a different one?

```mermaid
sequenceDiagram
    participant A as Host A 10.0.0.5
    participant SW as Switch
    participant B as Host B 10.0.0.9
    Note over A: Is 10.0.0.9 in my subnet? (IP AND mask) → yes
    A->>SW: ARP request (broadcast): who has 10.0.0.9?
    SW->>B: flooded to all ports in the VLAN
    B->>A: ARP reply (unicast): 10.0.0.9 is at MAC bb:bb...
    A->>SW: Frame dst MAC bb:bb, IP packet dst 10.0.0.9
    Note over SW: Looks up MAC table → forwards only to B's port
    SW->>B: Frame delivered
```

- **Same subnet:** ARP for the target's MAC, then the switch forwards by MAC. No router is involved.
- **Different subnet:** the host ARPs for the **default gateway's** MAC. The frame goes to the router with the *destination IP unchanged* but the *destination MAC = the router*. Each router hop rewrites the L2 header and decrements the TTL.

### 1.7 Subnets and subnet masks, and why they matter for security

- A **subnet mask** (e.g., `255.255.255.0` = `/24`) splits an IP into a **network part** and a **host part**. `10.0.20.37/24` → network `10.0.20.0`, 254 usable hosts.
- Hosts use it to decide "local (ARP directly) or remote (send to the gateway)".
- **Security value:** subnets (usually mapped to VLANs) are the building blocks of **segmentation**. You put servers, users, OT/IoT, management and guests in separate subnets, then filter between them with firewall or ACL rules. That limits lateral movement and broadcast-based attacks, and makes logs easier to read ("why is a printer subnet talking to the DB subnet?").
- 🔗 [Segmentation and zones](../notes/D3-Security-Architecture.md#obj-3-2)

### 1.8 Router vs switch

| | Switch | Router |
|---|---|---|
| Layer | 2 (L3 switches also route) | 3 |
| Forwards by | MAC address table | Routing table (IP prefixes) |
| Scope | Within a LAN / VLAN | Between networks |
| Broadcasts | Floods them within the VLAN | Stops them; each interface is its own broadcast domain |
| Security features | Port security, 802.1X, DHCP snooping, DAI, private VLANs | ACLs, NAT, often firewall features, routing protocol authentication |

### 1.9 How does traceroute work?

It sends packets with **TTL = 1, then 2, then 3…** Each router that decrements the TTL to 0 drops the packet and sends back **ICMP Time Exceeded**, which reveals that hop's address. The final host replies with ICMP Echo Reply (Windows `tracert` uses ICMP) or **ICMP Port Unreachable** (Linux/macOS `traceroute` uses high UDP ports by default; `-T` uses TCP SYN).

**Interview depth:** `* * *` hops usually mean a device that filters ICMP, not a dead path. Asymmetric routing means the return path can differ. For security, it's useful for finding where traffic is dropped (firewall placement) and for reconnaissance, which is why some networks rate-limit or block outbound ICMP Time Exceeded.

### 1.10 Which port does DNS use?

**UDP 53** for normal queries, and **TCP 53** for zone transfers and for responses too big for UDP (common with DNSSEC). Encrypted options: **DNS over TLS (DoT) on TCP 853** and **DNS over HTTPS (DoH) on 443**.

⚠️ **Trap:** saying "only UDP". Interviewers like the TCP follow-up. Also know the security angle: unrestricted outbound DNS gets used for **tunneling and exfiltration**, so force clients to the internal resolvers and watch for long random subdomains.

### 1.11 "Draw the network, then find where it broke"

This is a troubleshooting exercise. Draw a simple, realistic topology first and narrate as you go:

```mermaid
flowchart LR
    U["User VLAN<br/>10.10.0.0/24"] --> SW[Access switch]
    SW --> CORE[Core / L3 switch]
    CORE --> FW[Firewall]
    FW --> DMZ["DMZ: web server<br/>172.16.0.10"]
    FW --> INT["Server VLAN<br/>10.20.0.0/24"]
    FW --> ISP((Internet))
    DNS[Internal DNS] --- INT
```

Then work **bottom-up with evidence**:
1. **Scope:** one user, one VLAN or everyone? What changed recently?
2. **L1/L2:** link light, the right VLAN on the port, a MAC learned on the switch?
3. **L3:** IP, mask, gateway right? Ping the gateway, then the far side. Traceroute to see where it stops.
4. **DNS:** does the name resolve, and to the right IP? (`nslookup` / `dig`)
5. **L4:** is the port open and reachable? (`Test-NetConnection -Port`, `nc -zv`) Check firewall logs for denies.
6. **Application:** is the service up? TLS certificate errors? Look at the app logs.

What they're grading: a methodical approach, using logs as evidence, and saying how you'd confirm the fix.

---

## 2. Cryptography, PKI and TLS

### 2.1 Symmetric vs asymmetric encryption

Some interviewers say "synchronous vs asynchronous". They mean **symmetric vs asymmetric**, so confirm the term politely and answer that.

| | Symmetric | Asymmetric |
|---|---|---|
| Keys | One shared secret | Public/private key pair |
| Speed | Fast, so it's used for bulk data | Roughly 100–1000× slower |
| Examples | AES-GCM, ChaCha20-Poly1305 | RSA, ECC (ECDH, ECDSA, Ed25519) |
| Hard problem | Getting the key to the other side safely | Trusting that a public key belongs to who you think (hence PKI) |

**Real systems use both.** Asymmetric crypto agrees or protects a session key, and symmetric crypto encrypts the data. TLS, SSH, PGP and Signal all work this way.

### 2.2 Diffie-Hellman vs RSA

- **Diffie-Hellman (DH/ECDH)** is a **key agreement** protocol. Both sides combine their private value with the other side's public value and arrive at the same shared secret, which never crosses the wire. It **doesn't encrypt or sign** anything by itself.
- **RSA** is a public-key algorithm that can **encrypt** (e.g., wrap a key) and **sign**.
- **Why it matters:** old TLS "RSA key exchange" had the client encrypt the pre-master secret with the server's RSA key. Steal that key later and every recorded session decrypts. **Ephemeral DH (ECDHE)** creates fresh keys per session, which gives **forward secrecy** ([2.7](#27-what-is-perfect-forward-secrecy)). TLS 1.3 removed RSA key exchange entirely. RSA (or ECDSA) is still used there, but only to **sign** and so authenticate the server.
- ⚠️ Plain DH is **unauthenticated**, so an on-path attacker can run two separate exchanges. That's why the server signs its DH parameters with its certificate key.

### 2.3 How does HMAC work, and why is it built that way?

`HMAC(K, m) = H( (K ⊕ opad) ‖ H( (K ⊕ ipad) ‖ m ) )`

The key is mixed in twice, with two different pads, in **nested hashes**. The output proves **integrity and authenticity**: only someone holding K could produce it.

**Why not just `H(key ‖ message)`?** MD5, SHA-1 and SHA-2 are **Merkle–Damgård** hashes and are vulnerable to **length-extension attacks**. Given `H(K‖m)` and the length of K‖m, an attacker can compute `H(K‖m‖padding‖extra)` without knowing K, and so forge a valid MAC for a longer message. The outer hash in HMAC stops this, because the inner result is hashed again under a separate key derivation. The design also has a security proof that relies only on weak assumptions about the hash.

Extra points to make:
- Compare MACs in **constant time**, otherwise timing leaks let attackers guess them byte by byte.
- HMAC gives **no non-repudiation**: both sides share the key, so either could have made it. Use signatures when you need that.
- SHA-3 isn't vulnerable to length extension, but HMAC is still the standard construction.

### 2.4 How do I know it was you who sent this message?

Use a **digital signature**:
1. The sender hashes the message and **signs the hash with their private key** (RSA-PSS, ECDSA, Ed25519).
2. The receiver verifies with the sender's **public key**. That proves the message is **intact** and came from **the holder of that private key** (authenticity plus non-repudiation).
3. **Binding the key to a person or server** is what a certificate does: a trusted CA signs "this public key belongs to alice@corp". Without that you only know "someone with key X sent it."

Add **freshness** (a timestamp or nonce) so an old signed message can't be replayed. For a live session, mutual TLS does all of this at the transport layer.

### 2.5 Compress first or encrypt first?

**Compress, then encrypt.** Good ciphertext looks random and doesn't compress, so compressing afterwards does nothing.

**The nuance that impresses:** compressing *attacker-influenced data together with secrets*, then encrypting, leaks information through the **ciphertext length**. The **CRIME** and **BREACH** attacks recovered session cookies and CSRF tokens this way, which is why TLS-level compression was removed. So the full answer is: compress before encrypting, but **don't compress secrets in the same context as attacker-controlled input**, or add length padding or masking.

### 2.6 Should you encrypt all data at rest?

**Default to yes. Modern platforms make it close to free**: cloud storage and disk encryption with AES-NI, KMS-managed keys. It protects against lost or stolen disks, improper disposal and snapshots that get copied, and it ticks compliance boxes.

**But say what it doesn't do:** disk or volume encryption doesn't stop an attacker who comes **through the application** or a logged-in user, because the data is decrypted for them. For that you need **access control**, **field-level or application-level encryption** for the most sensitive fields, and **key separation** (keys in a KMS or HSM, not next to the data). The real work is **key management**: rotation, access policies on the keys, and audit logs of key use.

### 2.7 What is Perfect Forward Secrecy?

Each session uses **ephemeral key-agreement keys** (ECDHE) that are thrown away afterwards. If the server's long-term private key is stolen later, **past recorded sessions still can't be decrypted**, because that key was only ever used to sign. TLS 1.3 makes it mandatory.

Follow-up: forward secrecy also limits the damage from "harvest now, decrypt later" attacks on stolen keys. Against future quantum attacks on the key exchange itself, you'd add hybrid post-quantum key agreement (e.g., X25519 + ML-KEM, now shipping in browsers).

### 2.8 Explain PKI. How would you diagram it?

```mermaid
flowchart TB
    subgraph Trust["Trust anchors (pre-installed in OS/browser)"]
        ROOT["Root CA<br/>self-signed, kept OFFLINE"]
    end
    ROOT -- signs --> INT["Intermediate CA<br/>online, issues certs"]
    INT -- signs --> LEAF["Server certificate<br/>CN/SAN: www.example.com<br/>+ public key"]
    ADMIN["Server admin"] -- "1. generate key pair<br/>2. send CSR (public key + names)" --> INT
    INT -- "3. validate domain control<br/>4. return signed cert" --> ADMIN
    CLIENT["Browser"] -- "5. server presents leaf + intermediate" --> LEAF
    CLIENT -. "6. builds chain up to trusted root,<br/>checks signatures, dates, hostname,<br/>revocation (OCSP/CRL)" .-> ROOT
```

Points to make while drawing:
- The **private key never leaves the server**. The CSR carries only the public key.
- **Intermediates** protect the root: if an intermediate is compromised you revoke it, and the offline root survives.
- **Revocation** works through CRLs, OCSP and OCSP stapling. In practice revocation checking is weak, which is a big reason for **short-lived certificates** (ACME / Let's Encrypt, 90 days, with the industry moving even shorter).
- **Certificate Transparency** logs make mis-issued certificates publicly visible, and you can monitor CT logs for your own domains.
- 🔗 [PKI notes](../notes/D1-General-Security-Concepts.md#obj-1-4)

### 2.9 SSL, TLS and HTTPS: what's the difference, and what's TLS for?

- **SSL** is the old protocol family (SSL 2.0 and 3.0), now **broken and deprecated**. People still say "SSL" when they mean TLS.
- **TLS** is its successor. Use **1.2 or 1.3**. 1.0 and 1.1 are deprecated.
- **HTTPS** is simply **HTTP carried inside TLS**, normally on port 443.
- **What TLS provides:** **confidentiality** (encryption), **integrity** (AEAD tags), and **server authentication** (certificates), plus optional client authentication (mTLS). It does **not** hide the destination IP, or the hostname in SNI unless ECH is used, and it protects data only in transit.

### 2.10 Describe the TLS handshake

```mermaid
sequenceDiagram
    participant C as Client (browser)
    participant S as Server
    C->>S: ClientHello: TLS versions, cipher suites,<br/>key_share (ECDHE public value), SNI, random
    S->>C: ServerHello: chosen suite + key_share
    Note over C,S: Both compute the shared secret (ECDHE) → handshake keys
    S->>C: {EncryptedExtensions, Certificate,<br/>CertificateVerify (signature), Finished}
    Note over C: Verify cert chain + hostname,<br/>verify signature over the handshake
    C->>S: {Finished}
    Note over C,S: Application data encrypted with session keys (AES-GCM / ChaCha20)
```

**TLS 1.3 key points:** one round trip (1-RTT), with 0-RTT resumption possible but replayable. Forward secrecy is always on. Everything after ServerHello is encrypted, including the certificate. Weak options (RSA key exchange, CBC, RC4, SHA-1, renegotiation) are gone.

**TLS 1.2 difference to mention:** two round trips, the certificate is sent in clear, and either RSA key exchange or (EC)DHE can be used, so the cipher suite decides whether you get forward secrecy.

### 2.11 How do HTTPS certificates actually work, and where does the padlock come from?

The browser shows the padlock (Chrome now shows a neutral "tune" icon instead) only when **all** of these are true:
1. The TLS handshake completed with an acceptable protocol and cipher.
2. The server's certificate **chains to a root in the trust store** and every signature verifies.
3. The certificate is **within its validity dates** and not known to be revoked.
4. The **hostname matches** a SAN entry (wildcards cover one label only).
5. The page has **no mixed content** (all subresources loaded over HTTPS).

⚠️ **Trap:** "the padlock means the site is safe." It means the **connection** is encrypted to whoever controls that domain. Phishing sites get valid certificates easily. Domain-validated (DV) certificates prove domain control, not who the business is.

---

## 3. Identity, sessions and access

### 3.1 Authentication vs authorization

- **Authentication (AuthN)** answers *who are you?* It verifies identity: password, MFA, certificate, passkey.
- **Authorization (AuthZ)** answers *what are you allowed to do?* It applies policy: roles, attributes, ACLs.
- The order is AuthN first, then AuthZ on **every request**. Broken access control (the #1 risk in the OWASP Top 10) is usually an AuthZ failure: a logged-in user reads another user's records by changing an ID (IDOR).
- HTTP status codes follow the split: **401** = not authenticated, **403** = authenticated but not allowed.

### 3.2 How do cookies work?

The server sends `Set-Cookie: name=value; attributes`, and the browser automatically sends `Cookie: name=value` on later requests **to the matching domain and path**.

| Attribute | Security purpose |
|---|---|
| `Secure` | Only sent over HTTPS |
| `HttpOnly` | JavaScript can't read it, which limits theft through XSS |
| `SameSite=Lax/Strict` | Not sent on most cross-site requests, which blocks most CSRF |
| `Domain` / `Path` | Scope. Leave `Domain` out to keep the cookie host-only |
| `Max-Age` / `Expires` | Lifetime. Session cookies disappear when the browser closes |
| `__Host-` prefix | Forces `Secure`, no Domain and Path=/, which hardens against subdomain attacks |

### 3.3 How do sessions work?

HTTP is stateless, so after login the server creates a **session**:
1. The user authenticates.
2. The server generates a **long random session ID** (≥128 bits from a CSPRNG) and stores session data server-side (memory, Redis, DB).
3. The ID goes to the browser in a cookie (`Secure; HttpOnly; SameSite`).
4. Each request carries the cookie, and the server looks up the session.

**Session security checklist:** **rotate the session ID at login** (prevents session fixation) · idle and absolute timeouts · invalidate server-side on logout · re-authenticate for sensitive actions · bind the session to risk signals cautiously (IP changes are normal on mobile).

**Sessions vs tokens (JWT):** a server-side session can be revoked instantly but needs shared state. A self-contained token scales without state but is hard to revoke before it expires. Most mature systems use short-lived access tokens plus revocable refresh tokens.

### 3.4 Explain OAuth 2.0

**One line:** OAuth is a **delegated authorization** framework. It lets an app get a limited **access token** to call an API on the user's behalf **without ever seeing the user's password**.

```mermaid
sequenceDiagram
    participant U as User (browser)
    participant App as Client app
    participant AS as Authorization server
    participant API as Resource server (API)
    U->>App: Click "Connect calendar"
    App->>U: Redirect to AS (client_id, scope, redirect_uri, state, PKCE code_challenge)
    U->>AS: Log in + consent to scopes
    AS->>U: Redirect back with authorization code (+ state)
    U->>App: Code delivered to redirect_uri
    App->>AS: Exchange code + code_verifier (+ client secret)
    AS->>App: Access token (+ refresh token, + ID token if OIDC)
    App->>API: GET /events, Authorization: Bearer access_token
    API->>App: Data (if token valid + scope allows)
```

- **Authorization code + PKCE** is the recommended flow for web, mobile and SPAs. The **implicit** and **password** grants are deprecated.
- **Client credentials** is for machine-to-machine calls with no user.
- **OAuth isn't authentication.** **OpenID Connect** adds an **ID token** (a JWT) that says who logged in.
- **Common bugs:** a missing `state` (lets an attacker inject their own login, a form of CSRF), loose `redirect_uri` matching (token or code theft), over-broad scopes, tokens stored in localStorage (exposed to XSS), and not validating the token's audience.

### 3.5 Explain JWT

A **JSON Web Token** is `base64url(header).base64url(payload).signature`.

```mermaid
flowchart LR
    H["Header<br/>{alg: RS256, typ: JWT, kid}"] --- P["Payload (claims)<br/>{sub, iss, aud, exp, iat, scope}"] --- S["Signature<br/>sign(header.payload, key)"]
```

- It's **signed, not encrypted** (JWS). Anyone can decode the payload, so **never put secrets in it**. Use JWE if you need encryption.
- **Validate it properly:** verify the signature with the expected algorithm (**pin it, never trust the header's `alg`**), and check `exp`, `nbf`, `iss` and `aud`.
- **Classic attacks:** `alg: none`. **RS256 → HS256 confusion**, where the attacker signs with the server's public key used as an HMAC secret. Weak HMAC secrets cracked offline. `kid` header injection.
- **Trade-off:** tokens are stateless and fast, but **revoking them is hard**, so keep access tokens short-lived (minutes) and use refresh-token rotation.

### 3.6 How does Single Sign-On work?

The user signs in once at an **Identity Provider (IdP)** such as Entra ID, Okta or Google. Each application (**Service Provider**) trusts signed statements from the IdP instead of keeping its own passwords.

```mermaid
sequenceDiagram
    participant U as User
    participant SP as App (Service Provider)
    participant IdP as Identity Provider
    U->>SP: Access app
    SP->>U: Redirect with SAML AuthnRequest / OIDC auth request
    U->>IdP: Authenticate (password + MFA), or existing IdP session cookie
    IdP->>U: Signed SAML assertion / OIDC ID token
    U->>SP: Post assertion / code
    SP->>SP: Verify signature, audience, time, then create app session
    Note over U,IdP: Next app: IdP session already exists → no new login prompt
```

- **SAML** uses XML assertions and is common in enterprise. **OIDC** uses JSON/JWT on top of OAuth and suits modern and mobile apps.
- **Benefits:** one place for MFA and conditional access, instant de-provisioning, fewer passwords to steal.
- **Risk:** the IdP becomes a high-value target and a single point of failure. **Golden SAML** (a stolen token-signing key) lets an attacker forge logins to every app. Protect signing keys in an HSM and monitor for anomalous token issuance.

### 3.7 How does Kerberos work?

```mermaid
sequenceDiagram
    participant C as Client
    participant AS as KDC: Authentication Service
    participant TGS as KDC: Ticket Granting Service
    participant SVC as Service (e.g., file server)
    C->>AS: AS-REQ (user, timestamp encrypted with user's key)
    AS->>C: AS-REP: TGT (encrypted with krbtgt key) + session key
    C->>TGS: TGS-REQ: TGT + authenticator, "I want CIFS/fileserver"
    TGS->>C: TGS-REP: service ticket (encrypted with the service account's key)
    C->>SVC: AP-REQ: service ticket + authenticator
    SVC->>C: Access granted (optional mutual auth)
```

- Passwords never cross the network. Tickets are time-limited, and **clocks must be in sync** (default skew 5 minutes).
- The **KDC** runs on the domain controllers. The **krbtgt** account's key signs every TGT.
- **Attacks to know:** **Kerberoasting** (request service tickets, crack weak service-account passwords offline) · **AS-REP roasting** (accounts without pre-authentication) · **Golden ticket** (a stolen krbtgt hash lets you forge any TGT) · **Silver ticket** (forged service tickets) · **Pass-the-ticket**.
- **Defenses:** long random or gMSA service-account passwords, AES only, rotate krbtgt twice after a compromise, watch for RC4 ticket requests and anomalous TGS volume.

### 3.8 How does Active Directory work?

- A **directory service** for Windows networks. It stores users, groups, computers and policies in a hierarchy of **forest → domains → OUs**, replicated across **domain controllers**.
- **Protocols:** LDAP (directory queries), **Kerberos** (authentication, with NTLM as a legacy fallback), DNS (finding DCs through SRV records), SMB (SYSVOL and Group Policy).
- **Group Policy** pushes configuration. **Trusts** link domains and forests.
- **Security essentials:** tiered admin model (Domain Admins never log on to workstations), LAPS for local admin passwords, disable NTLMv1 and SMBv1, protect DCs as Tier 0, use BloodHound-style attack-path analysis to find risky permission chains, and monitor events 4624/4625/4769/4728.

### 3.9 What is RBAC and why do compliance frameworks require it?

**RBAC** gives permissions to **roles** (e.g., "AP clerk", "DB admin"), and people get roles, never direct permissions.

Frameworks such as SOC 2, ISO 27001, PCI DSS and HIPAA require it (or an equivalent) because it **puts least privilege into practice**, makes **access reviews workable** (review 30 roles, not 3,000 individual grants), supports **separation of duties** (the same role can't create and approve a payment), and gives auditors **evidence**: who has which role, approved by whom, reviewed when.

**Limits to mention:** role explosion. ABAC or policy-based rules handle context (device, location, time) better, and many organizations combine RBAC with attributes. 🔗 [Access control models](../notes/D4-Security-Operations.md#obj-4-6)

### 3.10 Same-Origin Policy and CORS

- **Same-Origin Policy (SOP):** a browser script from origin A (scheme + host + port) **can't read responses** from origin B. It stops evil.com's JavaScript from reading your bank's pages with your cookies. Note that SOP mostly blocks **reading**. Cross-origin **sending** (forms, images) is still allowed, which is why CSRF exists.
- **CORS** is a controlled **relaxation** of SOP. The server says which other origins may read its responses: `Access-Control-Allow-Origin`, plus preflight `OPTIONS` requests for non-simple methods and headers.
- **Misconfigurations:** reflecting any `Origin` back together with `Access-Control-Allow-Credentials: true` (any site can read authenticated data), trusting `null`, and regexes like `.*example.com` that also match `evilexample.com`. CORS is a **browser** control, so it never replaces server-side authorization.

---

## 4. Network defense

### 4.1 Common ports: their risks and mitigations

| Port | Service | Main risks | Mitigation |
|---|---|---|---|
| 21 / 23 | FTP / Telnet | Cleartext credentials | Disable; use SFTP and SSH |
| 22 | SSH | Brute force, weak or stolen keys | Keys only, no root login, MFA or certificates, restrict source IPs, fail2ban |
| 25 | SMTP | Open relay, spoofing | Relay restrictions, SPF/DKIM/DMARC, STARTTLS |
| 53 | DNS | Amplification, tunneling, zone transfer leaks | Restrict recursion and AXFR, egress controls, RRL |
| 80 / 443 | HTTP(S) | Web app attacks, cleartext on 80 | Redirect to HTTPS with HSTS, WAF, patching |
| 135/139/445 | RPC / SMB | Worms (WannaCry), relay attacks, lateral movement | Never expose to the internet, SMB signing, disable SMBv1 |
| 161 | SNMP | Default community strings leak config | SNMPv3, management VLAN only |
| 389 | LDAP | Cleartext binds, anonymous enumeration | LDAPS / signing and channel binding |
| 1433 / 3306 / 5432 / 27017 | Databases | Exposed to the internet, default credentials | Private network only, authentication, TLS |
| 3389 | RDP | Brute force, BlueKeep-class bugs, ransomware entry | VPN, ZTNA or RD Gateway, NLA, MFA, never exposed directly |
| 5900 | VNC | Weak or no auth | Tunnel over SSH or VPN |
| 6379 / 9200 | Redis / Elasticsearch | Often deployed with no auth | Bind to localhost or private, enable auth |

General principle: **expose as little as possible**, put admin interfaces behind a VPN or ZTNA, and watch for new listening ports (attack surface management). 🔗 [Ports cheat sheet](../cheatsheets/ports-protocols.md)

### 4.2 What's a firewall and how does it work, on-prem and in the cloud?

- **Packet filter (stateless):** checks each packet against ACLs (IPs, ports, protocol).
- **Stateful firewall:** tracks connections, so return traffic for an allowed outbound session is let in automatically. This is the baseline today.
- **NGFW:** adds application identification, user identity, IPS, URL filtering and TLS inspection.
- **WAF:** Layer 7, for HTTP only (SQLi, XSS, bots).
- Rules are processed **top-down, first match wins, implicit deny at the end**.

**In the cloud** the ideas are the same but the controls are distributed:

| AWS | Azure | Behavior |
|---|---|---|
| **Security group** | Network security group (NSG) | Stateful, allow-only rules, attached to an instance or ENI |
| **Network ACL** | (NSG at subnet level) | Stateless, allow and deny, at the subnet |
| AWS Network Firewall / third-party appliance | Azure Firewall | Central inspection, FQDN rules, IDS/IPS |
| AWS WAF | Azure WAF / Front Door | Layer 7 for web apps |

⚠️ In the cloud, **identity is the bigger perimeter**. An over-permissive IAM role can do more damage than an open port.

### 4.3 Write a firewall config that allows, limits and blocks access between networks

The interviewer wants to see **logic**, not perfect syntax. An example in Cisco ASA style, with object groups and least privilege:

```text
! Objects
object network WEB-DMZ
 host 172.16.0.10
object network APP-SERVERS
 subnet 10.20.0.0 255.255.255.0
object network USERS
 subnet 10.10.0.0 255.255.255.0
object network ADMIN-JUMP
 host 10.30.0.5

! Internet → DMZ web server: HTTPS only
access-list OUTSIDE-IN extended permit tcp any object WEB-DMZ eq https
access-list OUTSIDE-IN extended deny ip any any log
access-group OUTSIDE-IN in interface outside

! DMZ → app tier: only the web server, only the app port
access-list DMZ-IN extended permit tcp object WEB-DMZ object APP-SERVERS eq 8443
access-list DMZ-IN extended deny ip any any log
access-group DMZ-IN in interface dmz

! Users → app tier: HTTPS only; admin SSH only from the jump host
access-list INSIDE-IN extended permit tcp object USERS object APP-SERVERS eq https
access-list INSIDE-IN extended permit tcp object ADMIN-JUMP object APP-SERVERS eq ssh
access-list INSIDE-IN extended deny tcp object USERS object APP-SERVERS eq ssh log
access-list INSIDE-IN extended permit tcp object USERS any eq https
access-list INSIDE-IN extended deny ip any any log
access-group INSIDE-IN in interface inside

! "Limit": cap connections to the web server to blunt floods
class-map WEB-CLASS
 match access-list OUTSIDE-IN
policy-map OUTSIDE-POLICY
 class WEB-CLASS
  set connection conn-max 5000 embryonic-conn-max 500
service-policy OUTSIDE-POLICY interface outside
```

Talking points: specific rules before general ones, **explicit deny with logging** at the end, egress filtering (users shouldn't reach arbitrary ports), objects for readability, change control and peer review, and periodic rule-base cleanup (shadowed and unused rules).

### 4.4 IDS vs IPS

| | IDS | IPS |
|---|---|---|
| Placement | Out-of-band (SPAN/TAP) | **Inline** |
| Action | Alerts only | **Blocks** or drops in real time |
| Risk of a false positive | Noise | **Outage**, because legitimate traffic gets blocked |
| Failure | No impact on traffic | Needs a fail-open or fail-closed decision |

Both use **signatures** (known patterns, low false positives, blind to zero-days) and/or **anomaly or behavior** detection (catches new attacks, more noise). Encrypted traffic blinds network IDS unless you decrypt or use endpoint telemetry, which is one reason EDR and NDR took over much of this role. 🔗 [IDS/IPS notes](../notes/D4-Security-Operations.md#obj-4-5)

### 4.5 IPsec Phase 1 vs Phase 2

```mermaid
flowchart LR
    subgraph P1["IKE Phase 1 — protect the negotiation"]
        A["Authenticate peers<br/>(PSK or certificates)"] --> B["DH exchange → shared keys"] --> C["IKE SA established<br/>(one bidirectional)"]
    end
    subgraph P2["IKE Phase 2 — protect the data"]
        D["Negotiate ESP/AH, cipher,<br/>traffic selectors (which subnets)"] --> E["IPsec SAs<br/>(one per direction)"] --> F["Encrypted user traffic"]
    end
    P1 --> P2
```

- **Phase 1 (IKE SA):** the peers authenticate each other and build a **secure management channel**. IKEv1 has Main mode (6 messages) and Aggressive mode (3 messages, which leaks the PSK hash, so avoid it). IKEv2 uses IKE_SA_INIT plus IKE_AUTH.
- **Phase 2 (Child or IPsec SA):** inside that channel, negotiate the **SAs that encrypt actual traffic**: ESP, cipher, lifetimes, the **proxy IDs or traffic selectors**, and optionally **PFS** (a fresh DH exchange).
- **Troubleshooting tip:** Phase 1 failures usually mean auth or proposal mismatches (PSK, IKE version, DH group). Phase 2 failures usually mean **mismatched traffic selectors** or PFS settings.

### 4.6 How would you detect a DDoS attack?

**Signals:**
- **Volume:** sudden spikes in bps or pps on edge links, compared with the baseline (NetFlow/sFlow, SNMP interface counters).
- **Protocol mix:** a flood of UDP from port 53/123/11211 (reflection), a SYN flood (many SYNs, few completed handshakes), ICMP floods.
- **Source pattern:** many sources, odd geographies, spoofed or bogon ranges.
- **Application layer (L7):** high request rates to expensive endpoints (search, login) from many IPs with odd user agents, rising 5xx errors and latency while the network looks normal.
- **Health:** connection table exhaustion on firewalls and load balancers, CPU on servers.

**Response:** activate the ISP or cloud scrubbing service (Cloudflare, AWS Shield, Azure DDoS Protection), rate limiting, geo or ASN blocking, SYN cookies, scaling out behind a CDN, and having a playbook *before* the attack. Distinguish it from a **flash crowd** (legitimate users, e.g., a product launch) by checking request patterns and conversion.

### 4.7 How does threat modeling work?

The goal is to find design flaws **before** they're built. Four questions (Shostack): *What are we building? What can go wrong? What are we going to do about it? Did we do a good job?*

```mermaid
flowchart LR
    U((User)) -- "HTTPS" --> WEB["Web app"]
    WEB -- "SQL" --> DB[("Customer DB")]
    WEB -- "API call" --> PAY["Payment provider"]
    subgraph TB1["Trust boundary: internet → DMZ"]
    WEB
    end
    subgraph TB2["Trust boundary: DMZ → data tier"]
    DB
    end
```

1. **Model the system** with a data-flow diagram: actors, processes, data stores, flows, and **trust boundaries**.
2. **Find threats** at each element and boundary crossing with **STRIDE**: **S**poofing (→ authentication), **T**ampering (→ integrity), **R**epudiation (→ logging), **I**nformation disclosure (→ encryption, access control), **D**enial of service (→ availability), **E**levation of privilege (→ authorization).
3. **Rate and decide**: likelihood × impact (or DREAD/CVSS), then mitigate, accept or transfer.
4. **Track** the mitigations as tickets and revisit the model when the design changes.

Alternatives worth naming: PASTA (risk-centric), attack trees, MITRE ATT&CK for adversary behavior, LINDDUN for privacy.

### 4.8 Which network defense tools have you used?

Organize the answer by function so it doesn't become a list of logos:

| Function | Examples |
|---|---|
| Firewall / NGFW | pfSense/OPNsense, Palo Alto, Fortinet, cloud security groups |
| IDS / NDR | Suricata, Zeek, Snort, Security Onion |
| SIEM / log analytics | Microsoft Sentinel, Splunk, Elastic, Wazuh |
| EDR / XDR | Microsoft Defender for Endpoint, CrowdStrike, SentinelOne |
| Traffic analysis | Wireshark, tcpdump, NetFlow tools |
| Vulnerability scanning | Nessus, OpenVAS, Qualys, Nmap |

Then **tell one story**: "In my lab I sent Suricata alerts into a SIEM, wrote a detection for X, tuned out false positives from Y." Depth with one tool beats a long list. *(Use your own real stack.)*

---

## 5. Systems, hardening and incident handling

### 5.1 How do you harden a system?

Start from a **benchmark** rather than memory, then automate it:

1. **Baseline:** CIS Benchmark or DISA STIG for the OS or app. Apply it with GPO/Intune, Ansible or a golden image.
2. **Reduce attack surface:** remove unused packages, services, roles and ports. Disable legacy protocols (SMBv1, TLS 1.0, NTLMv1).
3. **Identity:** no shared accounts, unique local admin passwords (LAPS), MFA for admin, least privilege, no daily driving as admin.
4. **Patch:** OS, firmware and third-party apps, on a defined schedule with SLAs by severity.
5. **Protect:** EDR, host firewall (deny inbound by default), disk encryption, Secure Boot / TPM, application control (WDAC/AppLocker) where practical.
6. **Configure safely:** secure defaults for SSH, RDP and web servers, logging turned on (auditd / Windows advanced audit, PowerShell script-block logging), logs shipped off the host.
7. **Verify and maintain:** compliance scans (SCAP, Defender Vulnerability Management), drift detection, re-baseline after changes.

⚠️ Mention the trade-off: hardening can break things, so test in staging and give exceptions an owner and an expiry date. 🔗 [Hardening notes](../notes/D4-Security-Operations.md#obj-4-1)

### 5.2 How do you elevate permissions?

Answer both sides: the **legitimate** way, then how **attackers** do it and how you'd stop them.

- **Legitimate:** `sudo` (with a scoped sudoers file), Windows UAC / Run as administrator, **PAM / just-in-time elevation** (time-boxed, approved, recorded), separate admin accounts.
- **Attacker privilege-escalation classes** (concepts, not recipes):
  - Linux: misconfigured `sudo` rules, SUID binaries, writable cron jobs or scripts run by root, kernel exploits, exposed credentials in files or history, Docker group membership.
  - Windows: unquoted service paths, weak service or registry permissions, stored credentials, token impersonation privileges (SeImpersonate), unpatched local exploits, AD misconfigurations (ACL abuse, delegation).
- **Defenses:** patching, least privilege, auditing sudoers/SUID/services (Lynis, PingCastle/BloodHound for AD), EDR alerts on credential dumping and token manipulation, and logging of privileged use.

### 5.3 How does the kernel know which function to run for a user program's request?

Through **system calls**. A user-space program can't call kernel functions directly, so it asks:

```mermaid
flowchart LR
    APP["User program<br/>calls read()"] --> LIBC["libc wrapper<br/>puts syscall number in a register<br/>(e.g., rax = 0 for read on x86-64 Linux)"]
    LIBC --> TRAP["CPU instruction: syscall<br/>switch to kernel mode (ring 0)"]
    TRAP --> TABLE["Kernel looks up the number<br/>in the system call table"]
    TABLE --> HANDLER["Runs handler: sys_read()<br/>checks permissions, does the work"]
    HANDLER --> RET["Return value in register,<br/>back to user mode (ring 3)"]
```

- The **syscall number** is the index into the **system call table**. Arguments travel in registers.
- The kernel **validates** user pointers and permissions on every call. Bugs here lead to privilege escalation.
- **Security relevance:** **seccomp** filters which syscalls a process may make (used by Docker and Chrome). EDRs and auditd watch syscalls. Rootkits used to **hook the syscall table**, which is why kernels now make it read-only and Windows has PatchGuard.

### 5.4 You discover an infected host. What do you do?

Follow the IR lifecycle and say the **order**:

```mermaid
flowchart LR
    A["Detect & verify<br/>is it real? scope?"] --> B["Contain<br/>EDR isolate / quarantine VLAN<br/>keep it powered ON"]
    B --> C["Preserve evidence<br/>memory capture, disk image,<br/>logs, hashes, chain of custody"]
    C --> D["Investigate<br/>initial vector, persistence,<br/>lateral movement, data touched"]
    D --> E["Eradicate<br/>remove malware, reset creds,<br/>close the entry point"]
    E --> F["Recover<br/>reimage / restore clean,<br/>monitor closely"]
    F --> G["Lessons learned<br/>detections, controls, report"]
```

Key points:
- **Don't pull the power** first. RAM holds processes, network connections and keys. Isolate the network through EDR instead.
- **Scope beyond the one box:** search the SIEM/EDR for the same hashes, domains and IPs on other hosts. Check which accounts were used from that machine and **reset those credentials**.
- **Communicate:** notify the IR lead, follow the playbook, and involve legal or privacy if data may have been exposed.
- **Rebuild rather than "clean"** when there's any doubt about persistence.
- 🔗 [Incident response & forensics](../notes/D4-Security-Operations.md#obj-4-8)

### 5.5 If you were left alone with an unattended computer, how could it be abused?

They want to hear **threat awareness and physical-security defenses**, framed as an authorized assessment. Don't give a recipe.

- **What an attacker might try:** use an **unlocked session** (read email, plant persistence, copy data), plug in a **malicious USB** that acts as a keyboard (HID injection), **boot from external media** to read an unencrypted disk or reset passwords, attach hardware **keyloggers** or network implants, or abuse DMA ports on older systems.
- **Controls that defeat each one:**
  - Screen lock on short idle and a "lock when you walk away" culture
  - **Full-disk encryption with pre-boot authentication** (BitLocker + TPM + PIN)
  - BIOS/UEFI password, **boot order locked**, Secure Boot
  - USB device control (block unknown HID and mass storage) through EDR or GPO
  - Kernel DMA protection, disable unused ports
  - Physical security: badge areas, visitor escorts, cable locks, tamper-evident seals
  - Monitoring: alerts on new USB devices and new admin accounts

### 5.6 How would you harden your work laptop for DEF CON (or any hostile network)?

Assume every network is hostile and the device may be stolen or tampered with:

- **Best option:** take a **loaner or burner laptop** with no corporate credentials, wiped afterwards. If you must take the work laptop:
- **Network:** company VPN (always-on), avoid conference Wi-Fi or use your own hotspot, **turn off Bluetooth, NFC and auto-join**, forget saved networks, host firewall set to block all inbound.
- **Device:** fully patched before leaving, FDE with pre-boot PIN, BIOS password, Secure Boot, USB data blocked (use a charge-only "USB condom"), webcam cover.
- **Accounts:** hardware security keys / phishing-resistant MFA, no password reuse, log out of non-essential services, minimal data on disk.
- **Behavior:** never leave it unattended (hotel safes aren't secure), don't plug in found devices, don't charge from public USB, watch for shoulder surfing.
- **After:** check for tampering, rotate credentials if anything seemed off, and consider reimaging.

---

## 6. Web and application security

### 6.1 XSS vs CSRF

| | XSS (cross-site scripting) | CSRF (cross-site request forgery) |
|---|---|---|
| What happens | The attacker's **script runs in the victim's browser** on the trusted site | The victim's browser is tricked into **sending a request** to a site where they're logged in |
| What's abused | The site's trust in user input (no output encoding) | The site's trust in the browser (cookies sent automatically) |
| Attacker can | Read the page, steal tokens, act as the user, deface | Only **send** requests (transfer money, change email). They **can't read** the response |
| Types | Stored, reflected, DOM-based | GET- or POST-based |
| Defenses | **Context-aware output encoding**, input validation, **CSP**, HttpOnly cookies, safe templating frameworks | **SameSite cookies**, **anti-CSRF tokens**, re-auth for sensitive actions, check Origin/Referer |

⚠️ **XSS defeats CSRF defenses**: a script running on the page can read the CSRF token. Fix XSS first. 🔗 [Web attacks](../notes/D2-Threats-Vulnerabilities-Mitigations.md#obj-2-3)

### 6.2 What is XXE (XML External Entity)?

XML lets a document define **entities**, including **external** ones that point to a URI. If the parser processes external entities on untrusted input, an attacker can make the server:
- **read local files** (an entity pointing to `file:///etc/passwd` gets expanded into the response),
- make **server-side requests** (SSRF to internal services or cloud metadata),
- exfiltrate data out-of-band, or
- cause **denial of service** ("billion laughs": nested entity expansion).

**Fix:** **disable DTDs / external entity resolution** in the parser (the only reliable fix), use less complex formats (JSON) where possible, patch XML libraries, and validate input. Watch for XML hiding inside other formats: SVG uploads, DOCX/XLSX, SOAP, SAML.

### 6.3 Explain man-in-the-middle (on-path) attacks

The attacker positions themselves **between two parties** to read or change traffic.

```mermaid
flowchart LR
    V["Victim"] -- "thinks it's talking to the server" --> A["Attacker (on-path)"]
    A -- "relays / modifies" --> S["Server"]
    S -- "response" --> A
    A -- "relays / modifies" --> V
```

- **How they get there:** ARP poisoning, rogue or evil-twin Wi-Fi, DNS spoofing, malicious proxies, BGP hijacks, a compromised router.
- **What they do:** steal credentials and cookies, **SSL stripping** (downgrade HTTPS to HTTP), inject malware into downloads, change transactions.
- **Defenses:** TLS everywhere with proper **certificate validation**, **HSTS** (plus preload) to stop stripping, certificate pinning for mobile apps (carefully), mutual TLS between services, DAI/DHCP snooping on LANs, WPA3-Enterprise, DNSSEC/DoH, VPN on untrusted networks.

### 6.4 What is SSRF?

**Server-side request forgery:** the attacker makes the **server** send requests on their behalf, usually through a feature that fetches a URL (image import, webhook tester, PDF generator).

```mermaid
flowchart LR
    ATT["Attacker"] -- "url=http://169.254.169.254/latest/meta-data/iam/..." --> APP["Web app<br/>(fetches URLs)"]
    APP -- "request from INSIDE the network" --> META["Cloud metadata service<br/>/ internal admin panels"]
    META -- "temporary IAM credentials" --> APP
    APP -- "returns content" --> ATT
```

- **Why it's dangerous:** the server sits inside the trust boundary. It can reach **cloud metadata** (the Capital One 2019 breach), internal APIs, databases and admin consoles.
- **Defenses:** allowlist destinations (not denylist), block private, link-local and loopback ranges **after DNS resolution** (watch for DNS rebinding and redirects), require **IMDSv2** on AWS (session token plus hop limit), run fetchers in an isolated network segment with egress filtering, and don't return raw responses to users.

### 6.5 How would you build a website that secures client-server communication for authorized users?

Walk through the layers:

1. **Transport:** TLS 1.2+ only, HSTS, a modern cipher configuration, certificates automated with ACME.
2. **Authentication:** an IdP with OIDC, MFA (phishing-resistant for admins), secure password storage if local (Argon2id/bcrypt), rate limiting and lockout or backoff.
3. **Sessions:** `Secure; HttpOnly; SameSite` cookies, rotate the session at login, timeouts, server-side invalidation.
4. **Authorization:** check **on every request, server-side**, deny by default, object-level checks (no IDOR), RBAC/ABAC.
5. **Input and output:** validation, parameterized queries, output encoding, CSP, CSRF tokens.
6. **API protection:** schema validation, rate limits, short-lived scoped tokens, mTLS for service-to-service calls.
7. **Infrastructure:** WAF/CDN, servers in private subnets, secrets in a vault, least-privilege service identities.
8. **Detection:** security logging (auth events, admin actions), alerting, dependency scanning, pentests.

### 6.6 What are egghunters in exploit development?

A concept question. Show you understand it; you don't need to write shellcode.

- In some memory-corruption exploits, the attacker controls only a **small buffer** at the point where execution is hijacked, too small for the full payload. The large payload was placed **somewhere else in memory**, at an unknown address.
- An **egghunter** is a tiny first-stage stub (tens of bytes) that **searches memory** for a unique marker (the "egg", e.g., a 4-byte tag repeated twice), then jumps to the payload right after it.
- It uses safe memory-probing techniques (system calls or exception handling) so that reading unmapped pages doesn't crash the process.
- **Defensive relevance:** modern mitigations (**DEP/NX, ASLR, CFG/CET, stack canaries**) make classic stack exploits and egghunters much harder. That's why the answer to "how do we stop this class of bug?" is memory-safe languages, compiler hardening and patching.

### 6.7 How would you reverse-engineer a custom network protocol?

1. **Capture** traffic in a lab you're authorized to test (Wireshark/tcpdump), exercising one feature at a time.
2. **Look for structure:** fixed headers, magic bytes, length fields, sequence counters, message types. Diff captures of similar actions.
3. **Check encoding and encryption:** high entropy suggests compression or encryption. Look for TLS, base64, protobuf, custom XOR.
4. **Correlate with the client:** static analysis of the binary (Ghidra), dynamic hooking (Frida) to see data before encryption.
5. **Document and replay:** write a Wireshark Lua dissector or a Scapy model, then replay or mutate messages.
6. **Fuzz** fields (boofuzz) to find parsing bugs, and report them responsibly.

Mention scope and legality: only on systems you own or are authorized to test, and respect licence terms.

---

## 7. Databases and data protection

### 7.1 How would you secure a MongoDB database?

- **Network:** never internet-facing. Bind to private interfaces (`bindIp`), security groups or firewall restricted to the app servers. (Thousands of open MongoDB instances were wiped and held for ransom in 2017.)
- **Authentication:** enable it (`security.authorization: enabled`), use SCRAM-SHA-256 or x.509/LDAP/Kerberos, no default or shared admin.
- **Authorization:** built-in or custom roles per application, least privilege, separate admin and app accounts.
- **Encryption:** TLS in transit. Encryption at rest (WiredTiger encryption or volume-level with KMS keys). **Client-side field-level / Queryable Encryption** for the most sensitive fields.
- **Injection:** NoSQL injection through operators like `$ne` and `$where`, so validate types, sanitize operators and disable server-side JavaScript.
- **Operations:** auditing, patching, backups (tested), monitoring for unusual queries or exports.

### 7.2 How would you secure PostgreSQL?

- **Network:** `listen_addresses` limited to private, **`pg_hba.conf`** allowing only the specific hosts, users and databases, using `scram-sha-256` (never `trust`).
- **TLS:** `ssl = on`, with clients using `sslmode=verify-full`.
- **Roles:** no app use of the superuser, one role per application with least privilege, `REVOKE` defaults on the `public` schema, **row-level security** for multi-tenant data.
- **Secrets:** credentials from a vault, rotated. Consider short-lived IAM authentication on managed services (RDS, Azure).
- **Data:** encryption at rest (disk or managed service), `pgcrypto` or application-level encryption for sensitive columns.
- **Monitoring:** `pgaudit` for audit logging, logging of connections and DDL, alerts on privilege changes.
- **Code:** parameterized queries everywhere. Patch minor versions promptly.

### 7.3 Our database was stolen. Passwords were stored as a single round of SHA-256 with one static salt. Are we at risk, and what now?

**Yes, at high risk.**
- SHA-256 is **fast**: GPUs compute billions of hashes per second, so common and medium-strength passwords fall quickly to dictionary and rule attacks.
- A **static (global) salt** defeats generic rainbow tables, but once the attacker knows it (it's usually in the code or config they also stole), they crack **all users in one pass**, and identical passwords show up as identical hashes.

**What to do next:**
1. **Incident response:** contain and confirm the scope of the breach. Preserve evidence. Involve legal and privacy (breach notification obligations: GDPR 72 hours, Quebec Law 25, state laws).
2. **Force password resets** for all users, invalidate sessions and tokens, prioritize privileged accounts. Watch for credential-stuffing attempts.
3. **Notify users** honestly so they change reused passwords elsewhere.
4. **Fix the storage:** **Argon2id** (or scrypt/bcrypt) with a **unique random salt per user** and tuned cost, plus an optional **pepper** kept in an HSM/KMS. Migrate by re-hashing at next login, or **wrap** existing hashes immediately: `argon2id(sha256(salt‖pw))`.
5. **Add MFA**, breached-password checks, rate limiting, and review how the database got exfiltrated.

### 7.4 What are the common SQL aggregate functions?

The usual answer is **`COUNT`, `SUM`, `AVG`, `MIN`, `MAX`**. For a sixth, give one your database supports, such as **`GROUP_CONCAT` / `STRING_AGG`**, `STDDEV` or `VARIANCE`.

Security angle, for a security interview:

```sql
-- Top 10 source IPs with failed logins in the last hour
SELECT src_ip, COUNT(*) AS failures, MIN(ts) AS first_seen, MAX(ts) AS last_seen
FROM auth_events
WHERE outcome = 'FAIL' AND ts > now() - interval '1 hour'
GROUP BY src_ip
HAVING COUNT(*) > 20
ORDER BY failures DESC
LIMIT 10;
```

The same idea in **KQL** (Sentinel/Defender), which SOC roles use: `SigninLogs | where ResultType != 0 | summarize failures=count() by IPAddress | where failures > 20 | top 10 by failures`.

---

## 8. Tools, traffic analysis and forensics

### 8.1 nmap -sS vs -sT

(The flags are case-sensitive: `-sS` and `-sT`.)

```mermaid
sequenceDiagram
    participant N as Nmap
    participant T as Target port
    Note over N,T: -sS SYN "half-open" scan
    N->>T: SYN
    T->>N: SYN-ACK (port open)  /  RST (closed)
    N->>T: RST (never completes the handshake)
    Note over N,T: -sT TCP connect scan
    N->>T: SYN
    T->>N: SYN-ACK
    N->>T: ACK (full connection via OS connect())
    N->>T: RST/FIN
```

| | `-sS` SYN scan | `-sT` connect scan |
|---|---|---|
| Handshake | Half-open (SYN, SYN-ACK, RST) | Full three-way |
| Privileges | Needs raw sockets (root/admin) | Works as a normal user |
| Speed / noise | Faster; older apps may not log it | Slower; logged by the application as a connection |
| Default | Default when run as root | Default without privileges |

Both are visible to firewalls, IDS and EDR. "Stealth scan" is an outdated label.

### 8.2 How would you filter for X in Wireshark?

Know the difference: **capture filters** (BPF, set before capturing: `host 10.0.0.5 and port 443`) vs **display filters** (after capture, more expressive):

| Goal | Display filter |
|---|---|
| Traffic to or from a host | `ip.addr == 10.0.0.5` |
| A specific port | `tcp.port == 443` or `udp.port == 53` |
| HTTP requests | `http.request` / `http.request.method == "POST"` |
| DNS queries for a domain | `dns.qry.name contains "example"` |
| TLS handshakes / SNI | `tls.handshake.type == 1` / `tls.handshake.extensions_server_name contains "bank"` |
| SYNs without ACK (scans/floods) | `tcp.flags.syn == 1 && tcp.flags.ack == 0` |
| Resets | `tcp.flags.reset == 1` |
| Failed DNS lookups | `dns.flags.rcode != 0` |
| Exclude noise | `!(arp || mdns || ssdp)` |

Useful features: Follow TCP/HTTP Stream, Statistics → Conversations / Protocol Hierarchy, Export Objects (HTTP/SMB files), decrypting TLS with an `SSLKEYLOGFILE` in a lab.

### 8.3 Given a packet capture, identify the protocol, the traffic and any malicious intent

A repeatable approach:
1. **Overview:** Statistics → Protocol Hierarchy, Conversations, Endpoints. Who talks most? Any odd protocols or ports?
2. **Timeline:** when does activity start? Is there regular **beaconing** (the same interval and size, which suggests C2)?
3. **DNS:** domains queried. Random-looking (DGA) or very long subdomains (tunneling)? Newly registered domains?
4. **HTTP/TLS:** user agents, URIs, POST sizes, file downloads (Export Objects), SNI and certificate details (self-signed, mismatched), JA3/JA4 fingerprints.
5. **Lateral movement:** SMB, RDP or WinRM between internal hosts, Kerberos anomalies, many hosts scanned from one.
6. **Exfiltration:** large outbound transfers, odd ports, DNS/ICMP carrying data.
7. **Confirm** with threat intel (VirusTotal, abuse.ch) and **write it up**: indicators, timeline, likely technique (map to MITRE ATT&CK), recommended containment.

Practice sets: malware-traffic-analysis.net exercises, Security Onion sample PCAPs.

### 8.4 Would you try to decrypt a steganography image?

Clarify the wording: steganography **hides** data, and it may or may not *also* be encrypted. So the job is to **detect and extract** first, then decrypt if needed.

- **Triage:** `file`, `exiftool` (metadata, comments), `strings`, `binwalk` (appended or embedded files), and compare against the original image if one exists.
- **Analysis:** LSB analysis (`zsteg` for PNG/BMP), `steghide` / `stegseek` for JPEG with a passphrase, viewing colour planes (StegSolve), entropy and size anomalies.
- **In practice:** stego shows up in CTFs and occasionally in malware (payloads or C2 config hidden in images) and insider exfiltration. Hash the evidence and work on a copy.

### 8.5 How would you decrypt a call or message on an IP phone?

Treat it as "**how is VoIP protected, and when could it legitimately be accessed?**"

- **Signalling** (SIP) should be on **TLS (5061)**. **Media** (RTP) should be **SRTP**, with keys exchanged in SDES (inside the TLS-protected SIP) or **DTLS-SRTP** / ZRTP.
- **If it's unencrypted** (SIP on 5060 + RTP), anyone on-path can reconstruct calls. Wireshark has *Telephony → VoIP Calls → Play Streams*. That alone is the finding: enable TLS/SRTP and put voice in its own VLAN.
- **If it's encrypted properly**, you'd need the keys: with SDES you need the TLS session keys for the signalling. Lawful access goes through the **call manager or SBC recording features** with authorization, not by breaking crypto.
- Say plainly that intercepting calls without authorization is illegal (wiretapping laws).

### 8.6 How would you analyze a suspicious link in an email?

1. **Don't click on your workstation.** Report it through the phishing button.
2. **Inspect the email:** headers (Return-Path, Received chain, SPF/DKIM/DMARC results), display name vs real sender, reply-to mismatch, urgency cues.
3. **Inspect the URL statically:** expand shorteners, look for lookalike domains (punycode, typosquatting), check registration age (WHOIS), and query reputation (VirusTotal, URLscan, Talos).
4. **Detonate safely:** a sandbox (URLscan.io, Any.Run, Joe Sandbox) or an isolated VM with no credentials. Watch for redirects, credential-harvesting pages and downloads.
5. **Scope and respond:** search mail logs for other recipients and clicks (Defender for Office / Sentinel), purge matching emails, block the domain or URL, reset credentials for anyone who entered them, and add indicators to detections.

```mermaid
flowchart LR
    R["User reports email"] --> H["Header & sender analysis"] --> U["URL static checks<br/>WHOIS, reputation"] --> S["Sandbox detonation"]
    S --> D{"Malicious?"}
    D -- yes --> P["Purge from all mailboxes<br/>block domain/URL<br/>reset exposed creds<br/>hunt for clicks"]
    D -- no --> C["Close, give the reporter feedback"]
```

### 8.7 How would you keep tracking an iPhone even after it's wiped?

The legitimate version of this question is **corporate device management**, and that's how to answer. Tracking someone's personal device covertly is stalking and illegal, and it's fine to say so.

- **Why it's hard by design:** a wipe resets advertising IDs and app identifiers. iOS uses **private (randomized) Wi-Fi MAC addresses** and limits access to hardware identifiers (UDID, IMEI) from apps. Fingerprinting is deliberately restricted.
- **The correct enterprise answer:** **Automated Device Enrollment** through **Apple Business Manager** plus an MDM (Intune, Jamf). The device's serial number is registered to the organization, so **after a wipe it re-enrolls in MDM automatically at setup** and can't be used without supervision. **Activation Lock** (organization-managed) and **Lost Mode** cover theft.
- **Detection side:** in investigations, carriers and Apple can link IMEI/serial numbers under legal process. That's for law enforcement and legal teams, not ad-hoc tracking.

---

## 9. Cloud, DevSecOps and code review

### 9.1 What are the biggest AWS security risks?

Most cloud breaches come from **customer misconfiguration**, not from flaws in AWS itself:

| Risk | Example | Control |
|---|---|---|
| **Over-permissive IAM** | `*:*` policies, long-lived access keys, unused admin roles | Least privilege, IAM Access Analyzer, SSO + roles instead of IAM users, SCPs |
| **Leaked credentials** | Access keys in GitHub, CI logs, AMIs | Secret scanning, short-lived credentials (OIDC federation for CI), key rotation |
| **Public data** | Open S3 buckets, public snapshots | Block Public Access at account level, Macie, Config rules |
| **SSRF → metadata** | Stolen instance-role credentials | **IMDSv2 required**, scoped instance roles |
| **Exposed services** | Security groups open to `0.0.0.0/0` on 22/3389/DBs | SSM Session Manager instead of SSH, private subnets |
| **Missing visibility** | CloudTrail off in some regions | Org-wide CloudTrail, GuardDuty, Security Hub, Config |
| **Unpatched workloads** | EC2/containers with CVEs | Inspector, patching pipelines, immutable images |

Framing: the **shared responsibility model**. AWS secures the cloud, and you secure your configuration, identities and data. 🔗 [Cloud models](../notes/D3-Security-Architecture.md#obj-3-1)

### 9.2 How would you use CI/CD to improve security?

Shift checks left, automate them, and **fail builds on real risk** (not on everything, or people will bypass the gate):

```mermaid
flowchart LR
    DEV["Commit / PR"] --> PRE["Pre-commit:<br/>secret scan (gitleaks),<br/>linters"]
    PRE --> BUILD["Build:<br/>SAST (Semgrep/CodeQL)<br/>SCA (dependency CVEs)<br/>IaC scan (Checkov/tfsec)"]
    BUILD --> IMG["Container:<br/>image scan (Trivy/Grype)<br/>SBOM + signing (cosign)"]
    IMG --> TEST["Staging:<br/>DAST (ZAP),<br/>integration tests"]
    TEST --> DEPLOY["Deploy:<br/>policy gate (OPA/Kyverno),<br/>signed artifacts only"]
    DEPLOY --> RUN["Runtime:<br/>monitoring, CSPM,<br/>drift detection"]
```

Also: protected branches, required code review, **pipeline least privilege** (OIDC to the cloud, no static keys), pinned actions and dependencies, and security findings routed to the owning team with SLAs.

### 9.3 Design a pipeline for Docker images with proper security checks

1. **Base image:** minimal, trusted (distroless/alpine/Chainguard), **pinned by digest**, rebuilt regularly.
2. **Dockerfile linting** (hadolint): non-root `USER`, no secrets in layers, multi-stage builds, only the packages you need.
3. **Build** in an isolated runner. Generate an **SBOM** (Syft).
4. **Scan** for CVEs and misconfigurations (Trivy/Grype). **Block** on critical or high with a fix available, and track exceptions.
5. **Sign** the image and its attestations (cosign/Sigstore, SLSA provenance).
6. **Push** to a private registry with immutability and continuous rescanning.
7. **Admission control** in Kubernetes: only signed images from your registry, with no privileged pods, no root and read-only filesystems (Kyverno/Gatekeeper, Pod Security Standards).
8. **Runtime:** Falco or Defender for Containers for anomalous behavior, and network policies.

### 9.4 How would you design a secret storage system?

Don't build your own crypto. Use **HashiCorp Vault, AWS Secrets Manager or Azure Key Vault**. If you're asked to design one anyway, cover these points:

```mermaid
flowchart LR
    APP["Workload<br/>(authenticates with its<br/>identity: IAM role / K8s SA / mTLS)"] -- "request secret" --> API["Secrets API<br/>AuthN + policy check (least privilege)"]
    API --> STORE[("Encrypted store<br/>secrets encrypted with<br/>data keys")]
    STORE -.-> KMS["KMS / HSM<br/>master key never leaves<br/>(envelope encryption)"]
    API --> AUDIT["Audit log<br/>every read/write"]
    API -- "short-lived or dynamic credential" --> APP
```

- **Envelope encryption:** secrets are encrypted with data keys, data keys with a master key in an HSM/KMS.
- **Authentication by workload identity** (no "secret zero" stored in code), fine-grained policies, and audit logging of every access.
- **Dynamic, short-lived secrets** (e.g., DB credentials generated per request with a TTL) and automatic **rotation**.
- **High availability** and sealing/unsealing (Shamir key shares in Vault), backup and recovery.
- **Never** keep secrets in source code, container images, environment dumps or tickets.

### 9.5 How would you prevent supply-chain attacks?

- **Know what you run:** SBOMs for every build, an inventory of dependencies and of build tooling.
- **Control what comes in:** pin versions and hashes, use private mirrors or proxies (Artifactory), dependency review on PRs, watch for **typosquatting and dependency confusion** (scope internal package names), require maintainer reputation for new packages.
- **Protect the build:** hardened, ephemeral CI runners, least-privilege pipeline credentials, pinned GitHub Actions by commit SHA, two-person review for pipeline changes.
- **Prove integrity:** sign artifacts (Sigstore), produce **SLSA provenance**, verify signatures at deploy time.
- **Vendors:** third-party risk assessments, SOC 2 reports, contractual breach notification.
- **Detect and respond:** monitor advisories (OSV, GitHub alerts), have a plan for "a critical library is compromised today" (Log4Shell, xz-utils, SolarWinds).

### 9.6 How can GitHub webhooks be abused?

- **Forged webhooks:** if the receiver doesn't verify the **`X-Hub-Signature-256` HMAC** with the shared secret, anyone can send fake "push" events, which can trigger deployments or builds.
- **Replay** of old payloads (check delivery IDs and timestamps).
- **SSRF:** on self-hosted Git platforms, webhook URLs pointing at internal services. Restrict webhook destinations.
- **Secret leakage:** webhook secrets committed to repos or printed in CI logs.
- **Command injection** when a receiver passes payload fields (branch names, commit messages) into shell commands. Branch names can contain shell metacharacters.
- **Information exposure:** payloads include repo and user data, so use HTTPS endpoints only.

**Defenses:** verify signatures in **constant time**, allowlist GitHub's IP ranges as defense in depth, treat payloads as untrusted input, use least-privilege tokens for any follow-up API calls, and log deliveries.

### 9.7 How would you run a security code review? What are your first steps with a new repo?

**First steps (orientation):**
1. Understand **what the app does**, its users, data sensitivity and deployment. Read the README and architecture docs.
2. **Map the attack surface:** entry points (routes, APIs, message consumers, CLI args, file uploads), trust boundaries, authentication and authorization middleware.
3. Check **dependencies and config:** lockfiles (SCA scan), secrets in history (`gitleaks --log-opts=--all`), Dockerfiles, IaC, CI workflows.
4. Run **automated tools** (Semgrep/CodeQL) for broad coverage, and triage the findings.

**Then manual review, highest risk first:**
- AuthN/AuthZ logic (IDOR, missing checks, role confusion)
- Input handling → **sinks**: SQL, shell, file paths, templates, deserialization, XML parsers, redirects, SSRF-prone fetchers
- Crypto use (home-grown crypto, hardcoded keys, weak randomness, missing TLS verification)
- Error handling and logging (secrets in logs, verbose errors)
- Business logic (race conditions, workflow bypasses)

**Report** each finding with severity, a proof or reasoning, and a concrete fix. Prefer fixes in shared libraries over one-off patches.

### 9.8 Could you write a tool to search GitHub repos for secrets?

Yes. Explain the design, and mention existing tools (gitleaks, trufflehog, GitHub secret scanning) so you're not seen as reinventing the wheel:

- **Inputs:** clone repos (or use the API), and scan **full git history**, not just HEAD, plus all branches.
- **Detection:** regexes for known formats (AWS `AKIA…`, GitHub `ghp_…`, private key headers), **entropy** checks for random strings, and keyword context (`password=`, `secret`).
- **Reduce false positives:** allowlists, test-fixture paths, and **verification** (safely test whether a key is live with a harmless API call, only for your own org's keys).
- **Output:** file, commit, author, line, secret type, as JSON for the SIEM or tickets.
- **Response process:** **revoke and rotate first**, *then* clean history. Deleting the commit doesn't un-leak a key.

A minimal Python sketch:

```python
import re, subprocess, math, sys
PATTERNS = {
    "aws_access_key": re.compile(r"AKIA[0-9A-Z]{16}"),
    "github_token":   re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}"),
    "private_key":    re.compile(r"-----BEGIN (RSA|EC|OPENSSH) PRIVATE KEY-----"),
}
def entropy(s):  # Shannon entropy, high = random-looking
    return -sum(s.count(c)/len(s) * math.log2(s.count(c)/len(s)) for c in set(s))

log = subprocess.run(["git", "-C", sys.argv[1], "log", "-p", "--all"],
                     capture_output=True, text=True, errors="ignore").stdout
for n, line in enumerate(log.splitlines()):
    if not line.startswith("+"):
        continue
    for name, rx in PATTERNS.items():
        if rx.search(line):
            print(f"[{name}] diff line {n}: {line[:80]}")
    for token in re.findall(r"[A-Za-z0-9+/=_-]{32,}", line):
        if entropy(token) > 4.5:
            print(f"[high-entropy] diff line {n}: {token[:12]}…")
```

### 9.9 Given a CVE, walk through the vulnerability and how to mitigate it

Use a structure, then pick one you know well. Here's **Log4Shell (CVE-2021-44228)**:

1. **What it is:** Log4j 2 evaluated `${jndi:ldap://…}` lookups inside **logged strings**. Any attacker-controlled input that got logged (a User-Agent header, a username) made the server fetch and run remote code → **unauthenticated RCE**, CVSS 10.
2. **Why it was so bad:** Log4j was buried deep in transitive dependencies, so most organizations didn't know where they ran it. Exploitation was trivial and started within hours.
3. **Detection:** SBOM/SCA queries for log4j-core 2.0–2.14.1, scanning file systems for JARs (including nested ones), WAF/IDS signatures for `${jndi:` and its obfuscated variants, outbound LDAP/RMI connections from servers.
4. **Mitigation:** upgrade (2.17.1+ after follow-on CVEs). Interim measures: remove the `JndiLookup` class, **block egress** from servers (they shouldn't make arbitrary outbound LDAP connections), WAF rules.
5. **Lessons:** SBOMs and dependency inventory, egress filtering as defense in depth, and an emergency patch process.

The same template works for any CVE: *component → root cause → attack preconditions → impact → detection → fix → interim mitigations → lessons*. 🔗 [Vulnerability management](../notes/D4-Security-Operations.md#obj-4-3)

### 9.10 Whiteboard: how might an attacker compromise a Windows/Linux network without social engineering?

Answer as a **red-team methodology at the level of phases**, and pair each phase with the **detection or control** that would stop it. That's what a defensive interviewer wants to hear.

```mermaid
flowchart LR
    R["Recon<br/>external attack surface,<br/>exposed services"] --> I["Initial access<br/>unpatched VPN/web app,<br/>exposed RDP with weak creds"]
    I --> E["Execution & persistence<br/>web shell, scheduled task,<br/>new service"]
    E --> P["Privilege escalation<br/>local misconfig / unpatched"]
    P --> C["Credential access<br/>LSASS memory, Kerberoasting"]
    C --> L["Lateral movement<br/>SMB/WinRM/SSH with stolen creds"]
    L --> D["Domain dominance<br/>DC access, golden ticket"]
    D --> X["Objective<br/>exfiltration / ransomware"]
```

| Phase | Defensive control or detection |
|---|---|
| Recon / initial access | Attack-surface management, patch edge devices fast, MFA on VPN/RDP, no exposed admin services |
| Persistence | EDR, alerts on new services, scheduled tasks and autoruns, FIM on web roots |
| Privilege escalation | Patching, least privilege, LAPS, removing local admin |
| Credential access | Credential Guard, LSA protection, gMSA / strong service passwords, alerts on RC4 TGS requests |
| Lateral movement | Segmentation, host firewalls blocking workstation-to-workstation SMB, tiered admin model, PAW |
| Domain dominance | Protect DCs as Tier 0, monitor DCSync and replication rights, rotate krbtgt |
| Exfiltration / impact | Egress filtering, DLP, immutable offline backups, an IR plan |

Map the phases to **MITRE ATT&CK** tactics and you show you can turn offensive knowledge into detections.

---

## 10. Governance, risk and compliance

### 10.1 Explain SOC 2. What are the five Trust Services Criteria?

**SOC 2** is an **attestation report** from an independent CPA firm on a service organization's controls, under the AICPA **Trust Services Criteria**:

| Criterion | Question it answers |
|---|---|
| **Security** (required, the "common criteria") | Is the system protected against unauthorized access? |
| **Availability** | Is it available as committed (SLAs, DR)? |
| **Processing integrity** | Is processing complete, accurate, timely and authorized? |
| **Confidentiality** | Is information designated confidential protected? |
| **Privacy** | Is personal information collected, used, kept and disposed of properly? |

- **Type I** looks at control *design* at a point in time. **Type II** looks at design **and operating effectiveness** over a period (usually 6–12 months), and it's the one customers want.
- The organization picks which criteria are in scope. Security is always in.
- SOC 2 is common in North America for SaaS vendors and drives a lot of third-party risk reviews. 🔗 [Audits](../notes/D5-Program-Management-Oversight.md#obj-5-5)

### 10.2 How is ISO 27001 different?

| | SOC 2 | ISO/IEC 27001 |
|---|---|---|
| Output | Auditor's **report** (an opinion with control descriptions and test results) | **Certificate** of conformance |
| Focus | Controls relevant to the Trust Services Criteria | A whole **ISMS** (management system): risk assessment, policies, continual improvement |
| Controls | Defined by the org, mapped to the TSC | **Annex A**: 93 controls (2022 version) in 4 themes; inclusions and exclusions justified in a Statement of Applicability |
| Geography | Mostly US and Canada | International |
| Cycle | Annual Type II period | 3-year certificate with annual surveillance audits |

In short: ISO 27001 certifies that you **run a security management system**. SOC 2 reports **whether specific controls worked** over a period. Many companies do both and reuse the same control set.

### 10.3 What controls do these frameworks actually require?

Examples that show up in almost every audit:
- **Access:** MFA, RBAC, quarterly **access reviews**, prompt de-provisioning when people leave, PAM for admins.
- **Change management:** tickets, peer review and approval, separation between dev and prod, emergency change process.
- **Vulnerability and patch management:** scanning cadence, remediation SLAs by severity, pentests.
- **Logging and monitoring:** centralized logs, retention, alert review, incident response plan *and* tests.
- **Data protection:** encryption in transit and at rest, key management, data classification, retention and disposal.
- **Resilience:** backups with tested restores, BCP/DR plans and exercises.
- **Vendor management:** due diligence, contracts, periodic reviews.
- **People:** background checks, security awareness training, signed policies.
- **Governance:** risk assessments, approved policies, asset inventory.

The audit question is always "**show me the evidence**": tickets, screenshots, logs, review sign-offs. Automating evidence collection (Drata, Vanta, scripts) is a valued skill.

### 10.4 Governance vs risk vs compliance

- **Governance** sets **direction and accountability**: policies, roles, a security strategy aligned to business goals, board oversight. *Who decides and how?*
- **Risk management** **identifies, assesses and treats** risks against the organization's appetite (accept, mitigate, transfer, avoid). *What could hurt us, and what do we do about it?*
- **Compliance** **meets external and internal obligations** (laws, regulations, contracts, standards) and proves it. *Are we doing what we must, and can we show it?*

They feed each other: governance sets risk appetite, risk management chooses controls, and compliance checks and evidences them. ⚠️ Compliant doesn't mean secure. Compliance is the minimum standard, not the target. 🔗 [Governance & risk](../notes/D5-Program-Management-Oversight.md#obj-5-1)

### 10.5 Describe the NIST Risk Management Framework, and a project where you achieved compliance

**NIST RMF (SP 800-37)** has seven steps:

```mermaid
flowchart LR
    P["Prepare<br/>context, roles,<br/>risk strategy"] --> C["Categorize<br/>system impact<br/>(FIPS 199: L/M/H)"]
    C --> S["Select<br/>controls from<br/>SP 800-53 baseline"]
    S --> I["Implement<br/>controls +<br/>document (SSP)"]
    I --> A["Assess<br/>test controls<br/>(SP 800-53A)"]
    A --> AU["Authorize<br/>official accepts risk<br/>→ ATO"]
    AU --> M["Monitor<br/>continuous monitoring,<br/>POA&Ms"]
    M -.-> C
```

**For the project part, use STAR** and keep it honest:
- **Situation:** the system or service and the requirement (e.g., "needed SOC 2 Type II / a customer security assessment / an internal policy baseline").
- **Task:** your role and scope.
- **Action:** gap analysis against the framework → prioritized remediation (MFA, logging, access reviews, encryption) → documented policies and evidence → internal pre-audit.
- **Result:** the outcome in numbers (findings closed, audit passed with N exceptions, time to evidence reduced).

*(Use a real example. Course projects, thesis work or a lab mapped to NIST CSF/800-53 all count if you're clear about the context.)*

### 10.6 What does Zero Trust mean?

**"Never trust, always verify."** No implicit trust from network location. Every access request is **authenticated, authorized and continuously evaluated** using identity, device health and context, with **least privilege** and an **assume-breach** mindset (NIST SP 800-207).

```mermaid
flowchart LR
    U["User + device"] --> PEP["Policy Enforcement Point<br/>(ZTNA gateway, identity-aware proxy)"]
    PEP <--> PE["Policy Engine / Administrator<br/>signals: identity + MFA, device compliance,<br/>location, risk score, threat intel"]
    PEP -- "allow per-session,<br/>per-app, least privilege" --> APP["Specific application<br/>(not the whole network)"]
```

**In practice:** strong identity with phishing-resistant MFA, device posture checks (Intune/EDR compliance), conditional access, **micro-segmentation**, ZTNA instead of flat VPN access, encrypting internal traffic, and continuous monitoring. It's a strategy you adopt gradually, not a product you buy. 🔗 [Zero trust notes](../notes/D1-General-Security-Concepts.md#obj-1-2)

### 10.7 What is the NIST framework and why is it so influential?

"NIST framework" usually means the **Cybersecurity Framework (CSF) 2.0** (2024). It has six functions: **Govern, Identify, Protect, Detect, Respond, Recover**, broken into categories and subcategories, with **profiles** (current vs target) and **tiers** (maturity).

**Why it's influential:**
- **Free, vendor-neutral and outcome-based**, so it suits any size or sector.
- A **common language** between engineers and executives or boards.
- Maps to everything: ISO 27001, CIS Controls, SP 800-53 and sector regulations.
- Widely referenced by governments, regulators and insurers. CSF 2.0 added **Govern** to bring in governance and supply-chain risk.

Related NIST documents to name: **SP 800-53** (control catalog), **SP 800-37** (RMF), **SP 800-61** (incident handling), **SP 800-207** (zero trust), **SP 800-63** (digital identity).

---

## 11. Your experience (behavioral-technical)

These questions test whether you **actually do security**, not just study it. There's no model answer, only a good structure. Make each answer **specific, honest and measurable**, and prepare one real story for each.

### 11.1 Have you played CTFs?

- **If yes:** name the platform or event (picoCTF, Hack The Box, TryHackMe, CyberDefenders, a university CTF), your best categories, and **one challenge you can walk through**: what you saw, what you tried, what worked, what you learned.
- **If not much:** say so, then point to what you do instead (labs, blue-team challenges, home lab detections), and name one platform you're starting with.
- **Blue-team roles:** defensive CTFs (Blue Team Labs Online, CyberDefenders, Splunk Boss of the SOC) are more relevant than pure exploitation challenges.

### 11.2 What hardening have you done on your home network?

Structure it as layers, and only claim what you've really configured:

| Layer | Examples to draw from |
|---|---|
| Edge | Router firmware updated, admin interface not reachable from the WAN, UPnP and WPS off, default credentials changed |
| Wireless | WPA3 (or WPA2-AES), strong passphrase, separate **guest** and **IoT** SSIDs/VLANs |
| Segmentation | IoT and smart TVs can't reach laptops or the NAS. Lab VLAN isolated |
| DNS | Filtering resolver (Pi-hole / NextDNS / Quad9), logging queries |
| Endpoints | Disk encryption, automatic updates, password manager, MFA |
| Monitoring | Firewall/IDS (pfSense/OPNsense + Suricata), logs into a SIEM, alerts you actually look at |
| Remote access | No open ports. WireGuard/Tailscale instead of port forwarding |

End with **one thing you detected or fixed** because of it. That makes it real.

### 11.3 What security projects are you working on for fun?

Pick **one or two** and describe the problem, what you built, what you learned and what's next. Good examples:
- **This repository:** a structured Security+ review kit with a 542-question bank, a quiz CLI and validation scripts, plus this interview guide.
- A **home SOC lab** (SIEM + EDR + attack simulation with Atomic Red Team) with detections you wrote and tuned.
- **Automation:** a script or Logic App that enriches alerts, or a small tool (see [9.8](#98-could-you-write-a-tool-to-search-github-repos-for-secrets)).
- **Research:** a paper, thesis or write-up in your specialty (e.g., telecom or 5G/O-RAN security), explained in plain terms.

### 11.4 What repetitive task have you automated?

Use **STAR with numbers**:
- **Situation/task:** what was manual, how often, how long it took, and the risk of human error.
- **Action:** what you built (Python/PowerShell script, SOAR playbook, KQL scheduled rule, CI job), the integrations, and how you tested it.
- **Result:** time saved per week, fewer errors, faster response. Mention how you handled failure cases and documentation (automation that nobody else can maintain becomes technical debt).

Example shape: "Phishing reports took ~15 minutes each to triage. I built a playbook that pulls the headers, detonates URLs in a sandbox, checks reputation and posts a verdict. Triage dropped to ~2 minutes, and analysts only review edge cases."

---

## Coverage map

Question numbers refer to the order in Saed's original post (94 questions). Several of them overlap and are answered together. Entries link to the answer here.

| Original # | Answer | Original # | Answer |
|---|---|---|---|
| 1 | [1.4](#14-the-tcp-three-way-handshake-and-what-synack-means) | 48 | [5.2](#52-how-do-you-elevate-permissions) |
| 2 | [3.2](#32-how-do-cookies-work) | 49 | [11.2](#112-what-hardening-have-you-done-on-your-home-network) |
| 3 | [3.3](#33-how-do-sessions-work) | 50 | [5.4](#54-you-discover-an-infected-host-what-do-you-do) |
| 4 | [3.4](#34-explain-oauth-20) | 51 | [1.4](#14-the-tcp-three-way-handshake-and-what-synack-means) |
| 5 | [3.5](#35-explain-jwt) | 52 | [4.6](#46-how-would-you-detect-a-ddos-attack) |
| 6 | [2.8](#28-explain-pki-how-would-you-diagram-it) | 53 | [5.3](#53-how-does-the-kernel-know-which-function-to-run-for-a-user-programs-request) |
| 7 | [2.1](#21-symmetric-vs-asymmetric-encryption) | 54 | [6.7](#67-how-would-you-reverse-engineer-a-custom-network-protocol) |
| 8 | [2.10](#210-describe-the-tls-handshake) | 55 | [3.10](#310-same-origin-policy-and-cors) |
| 9 | [2.3](#23-how-does-hmac-work-and-why-is-it-built-that-way) | 56 | [6.1](#61-xss-vs-csrf) |
| 10 | [2.3](#23-how-does-hmac-work-and-why-is-it-built-that-way) | 57 | [6.2](#62-what-is-xxe-xml-external-entity) |
| 11 | [3.1](#31-authentication-vs-authorization) | 58 | [6.3](#63-explain-man-in-the-middle-on-path-attacks) |
| 12 | [2.2](#22-diffie-hellman-vs-rsa) | 59 | [6.4](#64-what-is-ssrf) |
| 13 | [3.7](#37-how-does-kerberos-work) | 60 | [6.6](#66-what-are-egghunters-in-exploit-development) |
| 14 | [2.5](#25-compress-first-or-encrypt-first) | 61 | [2.11](#211-how-do-https-certificates-actually-work-and-where-does-the-padlock-come-from) |
| 15 | [2.4](#24-how-do-i-know-it-was-you-who-sent-this-message) | 62 | [7.1](#71-how-would-you-secure-a-mongodb-database) |
| 16 | [2.6](#26-should-you-encrypt-all-data-at-rest) | 63 | [7.2](#72-how-would-you-secure-postgresql) |
| 17 | [2.7](#27-what-is-perfect-forward-secrecy) | 64 | [7.3](#73-our-database-was-stolen-passwords-were-stored-as-a-single-round-of-sha-256-with-one-static-salt-are-we-at-risk-and-what-now) |
| 18 | [4.1](#41-common-ports-their-risks-and-mitigations) | 65 | [7.4](#74-what-are-the-common-sql-aggregate-functions) |
| 19 | [1.10](#110-which-port-does-dns-use) | 66 | [11.1](#111-have-you-played-ctfs) |
| 20 | [2.9](#29-ssl-tls-and-https-whats-the-difference-and-whats-tls-for) | 67 | [8.4](#84-would-you-try-to-decrypt-a-steganography-image) |
| 21 | [2.9](#29-ssl-tls-and-https-whats-the-difference-and-whats-tls-for) | 68 | [8.5](#85-how-would-you-decrypt-a-call-or-message-on-an-ip-phone) |
| 22 | [4.7](#47-how-does-threat-modeling-work) | 69 | [4.8](#48-which-network-defense-tools-have-you-used) |
| 23 | [1.7](#17-subnets-and-subnet-masks-and-why-they-matter-for-security) | 70 | [8.1](#81-nmap--ss-vs--st) |
| 24 | [1.7](#17-subnets-and-subnet-masks-and-why-they-matter-for-security) | 71 | [8.2](#82-how-would-you-filter-for-x-in-wireshark) |
| 25 | [1.9](#19-how-does-traceroute-work) | 72 | [8.3](#83-given-a-packet-capture-identify-the-protocol-the-traffic-and-any-malicious-intent) |
| 26 | [1.11](#111-draw-the-network-then-find-where-it-broke) | 73 | [5.5](#55-if-you-were-left-alone-with-an-unattended-computer-how-could-it-be-abused) |
| 27 | [4.3](#43-write-a-firewall-config-that-allows-limits-and-blocks-access-between-networks) | 74 | [8.7](#87-how-would-you-keep-tracking-an-iphone-even-after-its-wiped) |
| 28 | [1.2](#12-explain-tcpip-concepts) | 75 | [9.2](#92-how-would-you-use-cicd-to-improve-security) |
| 29 | [1.1](#11-walk-me-through-the-osi-model-and-what-each-layer-adds-to-a-packet) | 76 | [9.3](#93-design-a-pipeline-for-docker-images-with-proper-security-checks) |
| 30 | [1.8](#18-router-vs-switch) | 77 | [9.4](#94-how-would-you-design-a-secret-storage-system) |
| 31 | [10.5](#105-describe-the-nist-risk-management-framework-and-a-project-where-you-achieved-compliance) | 78 | [11.3](#113-what-security-projects-are-you-working-on-for-fun) |
| 32 | [1.6](#16-how-does-a-packet-get-between-two-hosts-on-the-same-network-and-a-different-one) | 79 | [5.6](#56-how-would-you-harden-your-work-laptop-for-def-con-or-any-hostile-network) |
| 33 | [1.3](#13-tcp-vs-udp-which-is-more-secure) | 80 | [9.5](#95-how-would-you-prevent-supply-chain-attacks) |
| 34 | [1.4](#14-the-tcp-three-way-handshake-and-what-synack-means) | 81 | [9.7](#97-how-would-you-run-a-security-code-review-what-are-your-first-steps-with-a-new-repo) |
| 35 | [4.5](#45-ipsec-phase-1-vs-phase-2) | 82 | [9.6](#96-how-can-github-webhooks-be-abused) |
| 36 | [9.1](#91-what-are-the-biggest-aws-security-risks) | 83 | [9.7](#97-how-would-you-run-a-security-code-review-what-are-your-first-steps-with-a-new-repo) |
| 37 | [2.11](#211-how-do-https-certificates-actually-work-and-where-does-the-padlock-come-from) | 84 | [9.8](#98-could-you-write-a-tool-to-search-github-repos-for-secrets) |
| 38 | [2.9](#29-ssl-tls-and-https-whats-the-difference-and-whats-tls-for) | 85 | [8.6](#86-how-would-you-analyze-a-suspicious-link-in-an-email) |
| 39 | [1.5](#15-is-arp-tcp-or-udp) | 86 | [9.9](#99-given-a-cve-walk-through-the-vulnerability-and-how-to-mitigate-it) |
| 40 | [1.1](#11-walk-me-through-the-osi-model-and-what-each-layer-adds-to-a-packet) | 87 | [11.4](#114-what-repetitive-task-have-you-automated) |
| 41 | [9.10](#910-whiteboard-how-might-an-attacker-compromise-a-windowslinux-network-without-social-engineering) | 88 | [10.1](#101-explain-soc-2-what-are-the-five-trust-services-criteria) |
| 42 | [6.5](#65-how-would-you-build-a-website-that-secures-client-server-communication-for-authorized-users) | 89 | [10.2](#102-how-is-iso-27001-different) |
| 43 | [3.8](#38-how-does-active-directory-work) | 90 | [10.3](#103-what-controls-do-these-frameworks-actually-require) |
| 44 | [3.6](#36-how-does-single-sign-on-work) | 91 | [10.4](#104-governance-vs-risk-vs-compliance) |
| 45 | [4.2](#42-whats-a-firewall-and-how-does-it-work-on-prem-and-in-the-cloud) | 92 | [10.6](#106-what-does-zero-trust-mean) |
| 46 | [4.4](#44-ids-vs-ips) | 93 | [3.9](#39-what-is-rbac-and-why-do-compliance-frameworks-require-it) |
| 47 | [5.1](#51-how-do-you-harden-a-system) | 94 | [10.7](#107-what-is-the-nist-framework-and-why-is-it-so-influential) |

---

*Answers are study notes for interview practice. Check version-specific details (e.g., TLS, cloud service names, framework revisions) against current official documentation before relying on them.*
