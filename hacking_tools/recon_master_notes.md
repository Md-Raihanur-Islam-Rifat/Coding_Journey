# Project 08: Automated Recon & OSINT Tool (`recon_master.py`)

## Overview
A Python-based reconnaissance automation tool built using standard libraries (`socket`, `ssl`, `urllib.parse`). It combines passive OSINT techniques with active TCP port scanning to map a target's attack surface and generate structured reports.

## Key Features
1. **DNS & IP Resolution:** Resolves target domain names into IPv4 addresses using `socket.gethostbyname()`.
2. **SSL/TLS & SAN Extraction:** Performs a TLS handshake on port `443` to extract certificate ownership (`organizationName`) and hidden subdomains via Subject Alternative Names (`SAN`).
3. **Critical Port Scanner:** Uses non-blocking TCP sockets (`connect_ex`) to identify open high-value service ports (`21, 22, 23, 25, 53, 80, 443, 3306, 8080, 8443`).
4. **Automated Google Dork Generator:** URL-encodes high-impact Google Dork queries to uncover exposed directories, sensitive files (`.env`, `.sql`, `.bak`), and parameterized endpoints.

## Security Impact & Attack Surface
* **Exposed Ports:** Open management or database ports (e.g., `22/SSH`, `23/Telnet`, `3306/MySQL`) exposed to the public internet invite brute-force attacks and unauthenticated access.
* **Information Leakage via SAN:** Internal or staging subdomains listed in public SSL certificates allow attackers to discover unhardened assets or bypass WAF protections (e.g., Cloudflare) if origin IPs are exposed.
* **Indexed Sensitive Files:** Misconfigured web servers allow search engines to index configuration files and directory listings.

## Remediation & Defensive Hardening
* **Network Segmentation & Firewalls:** Restrict administrative and database ports (`22`, `3306`, `8080`) using firewall allowlists or VPNs rather than exposing them publicly.
* **Disable Directory Listing:** Configure web servers (Apache/Nginx) to disable automatic directory indexing (`Options -Indexes`).
* **Separate Certificates:** Avoid bundling internal/staging hostnames into public-facing production SSL/TLS certificates.
* **Robots & Access Controls:** Protect sensitive files (`.env`, backups) outside the web root and enforce strict server-level access rules.
