# Ports & Secure Protocol Swaps

| Insecure | Port | Secure replacement | Port |
|---|---|---|---|
| Telnet | 23 | SSH | 22 |
| FTP | 20/21 | SFTP (over SSH) / FTPS | 22 / 989-990 |
| HTTP | 80 | HTTPS (TLS) | 443 |
| LDAP | 389 | LDAPS | 636 |
| SMTP | 25 | SMTP + STARTTLS / SMTPS | 587 / 465 |
| POP3 | 110 | POP3S | 995 |
| IMAP | 143 | IMAPS | 993 |
| SNMPv1/v2c | 161/162 | SNMPv3 (auth + encryption) | 161/162 |
| DNS | 53 | DNSSEC (integrity, *not* confidentiality) / DoH | 53 / 443 |
| RTP | — | SRTP | — |
| NTP | 123 | NTS | — |

**Others to know cold**: DHCP 67/68 · TFTP 69 · Kerberos 88 · NetBIOS 137-139 · SMB 445 · Syslog 514 (TLS 6514) · RDP 3389 · MS-SQL 1433 · MySQL 3306 · RADIUS 1812/1813 · TACACS+ 49 · SIP 5060/5061 · IPsec IKE UDP 500 / NAT-T 4500 · L2TP 1701.

**Protocol facts**
- **TLS 1.3** — removed weak ciphers, PFS mandatory. SSL / TLS 1.0/1.1 = deprecated.
- **IPsec**: AH = integrity + auth (no encryption). ESP = encryption + integrity. Transport = payload only; Tunnel = whole packet (site-to-site).
- **DNSSEC** signs records → stops cache poisoning; doesn't encrypt.
- **SNMPv3** is the only version you should pick.
- **RADIUS** (UDP, encrypts password only, network access) vs **TACACS+** (TCP 49, encrypts full payload, separates AAA — device admin).
- **Kerberos**: tickets (TGT), KDC, time sync matters (clock skew breaks auth).
