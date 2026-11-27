# Domain 2 — Threats, Vulnerabilities, and Mitigations (22%)

> ⚠️ = historical weak spot.

---

## 2.1 Threat actors and motivations ⚠️

| Actor | Resources / sophistication | Typical motivation |
|---|---|---|
| Nation-state | Very high; **APT** (long, stealthy) | Espionage, war, disruption |
| Organized crime | High; professional | Financial (ransomware, fraud) |
| Hacktivist | Low–medium | Ideology/philosophy, defacement, DDoS, leaks |
| Insider threat | Has **internal access** | Revenge, financial, carelessness |
| Unskilled attacker (script kiddie) | Low; uses others' tools | Thrill, notoriety |
| Shadow IT | Internal, well-meaning | Convenience — unapproved SaaS/devices |

- Attributes: **internal vs external**, resources/funding, level of sophistication.
- Motivations list: data exfiltration, espionage, service disruption, blackmail, financial gain, philosophical/political, ethical, revenge, disruption/chaos, war.

---

## 2.2 Threat vectors and attack surfaces

- **Message-based**: email (phishing), SMS (**smishing**), IM.
- **Image-based**, **file-based** (macro docs, PDFs), **voice call** (**vishing**), **removable device** (USB drop), **vulnerable software** (client-based vs agentless), **unsupported systems** (EOL), **unsecure networks** (wireless, wired, Bluetooth), **open service ports**, **default credentials**, **supply chain** (MSPs, vendors, suppliers).

**Human vectors / social engineering** ⚠️
| Term | Meaning |
|---|---|
| Phishing / spear / whaling | Mass / targeted / executives |
| Vishing / smishing | Voice / SMS (**channels**) |
| **Pretexting** | Invented scenario/identity to justify the ask (**technique**) |
| Impersonation | Pretending to be someone (IT, CEO) |
| **BEC** | Compromised/spoofed exec email → wire fraud |
| Watering hole | Infect a site the target group visits |
| Typosquatting | `gooogle.com` |
| Brand impersonation | Fake bank site/logo |
| Misinformation / disinformation | False info (accidental / deliberate) |

---

## 2.3 Types of vulnerabilities

- **Application**: memory injection, **buffer overflow** ⚠️ (writing past buffer → overwrite return address; *stack-based* is the classic), **race condition / TOC-TOU**, malicious update.
- **OS-based**, **web-based**: **SQLi** (`' OR 1=1--` → parameterized queries), **XSS** ⚠️ (*reflected* = in the link/response; *stored* = saved on server, hits every visitor; *DOM* = client-side script).
- **Hardware**: firmware, **end-of-life**, legacy.
- **Virtualization**: **VM escape**, resource reuse.
- **Cloud-specific**, **supply chain** (service/hardware/software provider), **cryptographic** (weak algorithms), **misconfiguration**, **mobile** (side loading, **jailbreaking/rooting**), **zero-day** (no patch exists).

---

## 2.4 Indicators of malicious activity (scenario-heavy)

**Malware** ⚠️
| Type | Tell-tale |
|---|---|
| Ransomware | Files encrypted + ransom note |
| Trojan | Looks legit, hides payload |
| RAT | Trojan + remote control/backdoor |
| Worm | **Self-propagates** across network, no user action |
| Virus | Needs host file + user action |
| Spyware / keylogger | Captures activity / keystrokes |
| Bloatware | Pre-installed unwanted apps |
| Logic bomb | Triggers on date/event (often insider) |
| Rootkit | Hides in kernel/boot; evades OS tools |
| Fileless | Lives in memory/PowerShell/WMI; little on disk |

**Physical**: brute force (door), RFID cloning, environmental. **Network**: DDoS (amplified/reflected), DNS attacks (poisoning), wireless (evil twin, rogue AP, deauth), **on-path** (MITM), credential replay, malicious code. **Application**: injection, buffer overflow, replay, privilege escalation, forgery (**CSRF** = forces victim's browser to send authenticated request; **SSRF** = server makes requests for attacker), directory traversal (`../../etc/passwd`). **Cryptographic**: downgrade, collision, birthday. **Password**: spraying (one password, many accounts — avoids lockout), brute force, dictionary.

**Indicators**: account lockout, concurrent session usage, blocked content, **impossible travel**, resource consumption, resource inaccessibility, out-of-cycle logging, published/documented (leak posted), missing logs.

---

## 2.5 Mitigation techniques

Segmentation · access control (ACL, permissions) · application **allow list** · isolation · patching · encryption · monitoring · **least privilege** · configuration enforcement · decommissioning · **hardening** (EDR, host firewall, HIPS, disable ports/protocols, change default passwords, remove unnecessary software).

### Quick traps
- Login fails across **many accounts** from one IP with one password → **password spraying**.
- Same user logs in Montreal and Lagos 10 min apart → **impossible travel**.
- Script persists in visitor comments → **stored XSS**.
- Malware spreads with no clicks → **worm**.
- Unapproved Dropbox use by marketing → **shadow IT**.
