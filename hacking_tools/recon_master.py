import socket
import ssl
import urllib.parse
from datetime import datetime

# কমন গুরুত্বপূর্ণ পোর্ট এবং তাদের সার্ভিসের নাম
COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    443: "HTTPS",
    3306: "MySQL",
    8080: "HTTP-Proxy",
    8443: "HTTPS-Alt"
}

def clean_domain(raw_input):
    """ইনপুট থেকে http://, https:// বা / পরিষ্কার করে শুধু মূল ডোমেইন রাখবে"""
    domain = raw_input.strip().lower()
    domain = domain.replace("https://", "").replace("http://", "")
    return domain.split("/")[0]

def get_ip(domain):
    """ডোমেইনের IPv4 ঠিকানা বের করবে"""
    try:
        ip = socket.gethostbyname(domain)
        return ip
    except socket.gaierror:
        return None

def get_ssl_info(domain):
    """SSL সার্টিফিকেট থেকে Organization এবং সাব-ডোমেইন (SAN) বের করবে"""
    context = ssl.create_default_context()
    try:
        with socket.create_connection((domain, 443), timeout=5) as sock:
            with context.wrap_socket(sock, server_hostname=domain) as ssock:
                cert = ssock.getpeercert()
                
                # মালিক প্রতিষ্ঠানের নাম বের করা
                subject = dict(x[0] for x in cert.get('subject', []))
                org = subject.get('organizationName', 'Not Disclosed / Proxy')
                
                # SAN (Subject Alternative Names) থেকে সাব-ডোমেইন বের করা
                san_list = [value for key, value in cert.get('subjectAltName', []) if key == 'DNS']
                return org, san_list
    except Exception as e:
        return f"SSL Error: {e}", []

def generate_dorks(domain):
    """বাগ বাউন্টির জন্য সেরা Google Dork লিংক তৈরি করবে"""
    dorks = {
        "Subdomains & Hidden Paths": f"site:*.{domain} -www",
        "Open Directories": f'site:{domain} intitle:"index of"',
        "Sensitive Files (SQL/ENV/PDF)": f"site:{domain} ext:sql OR ext:env OR ext:log OR ext:bak OR ext:pdf",
        "Admin & Login Panels": f"site:{domain} inurl:admin OR inurl:login OR inurl:dashboard OR inurl:portal",
        "URL Parameters (XSS/SQLi)": f'site:{domain} inurl:"?id=" OR inurl:"?url=" OR inurl:"?redirect="'
    }
    formatted_dorks = {}
    for title, query in dorks.items():
        encoded = urllib.parse.quote(query)
        formatted_dorks[title] = f"https://www.google.com/search?q={encoded}"
    return formatted_dorks

def scan_ports(ip):
    """কমন পোর্টগুলো খোলা আছে কি না তা চেক করবে"""
    open_ports = []
    for port, service in COMMON_PORTS.items():
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1.0)
        try:
            result = sock.connect_ex((ip, port))
            if result == 0:
                open_ports.append((port, service))
        except socket.error:
            pass
        finally:
            sock.close()
    return open_ports

def main():
    print("=" * 60)
    print("   RECON MASTER v1.0 - Automated OSINT & Port Scanner")
    print("   Authorized Security Testing & Educational Use Only")
    print("=" * 60)
    
    raw_target = input("\n[?] Enter target domain (e.g., scanme.nmap.org): ")
    domain = clean_domain(raw_target)
    
    if not domain:
        print("[!] Invalid domain entered. Exiting.")
        return

    report_lines = []
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    report_lines.append(f"Recon Report for: {domain} | Generated: {timestamp}\n" + "=" * 60)

    # ১. IP রেজোলিউশন
    print(f"\n[*] Resolving IP address for {domain}...")
    ip = get_ip(domain)
    if not ip:
        print(f"[!] Could not resolve {domain}. Check domain name or internet.")
        return
    print(f"[+] Target IP: {ip}")
    report_lines.append(f"\n[1] Target IP: {ip}")

    # ২. SSL/TLS ইনফরমেশন
    print("\n[*] Fetching SSL/TLS Certificate details...")
    org, san_list = get_ssl_info(domain)
    print(f"[+] Organization: {org}")
    report_lines.append(f"\n[2] SSL Organization: {org}")
    if san_list:
        print(f"[+] Found {len(san_list)} domains in SSL SAN:")
        report_lines.append("    SSL Alternative Domains (SAN):")
        for sub in san_list[:15]:  # স্ক্রিনে প্রথম ১৫টি দেখাবে
            print(f"    - {sub}")
            report_lines.append(f"    - {sub}")
    else:
        print("[-] No SSL SAN records found (Port 443 might be closed).")

    # ৩. পোর্ট স্ক্যানিং
    print(f"\n[*] Scanning top {len(COMMON_PORTS)} critical ports on {ip}...")
    open_ports = scan_ports(ip)
    report_lines.append("\n[3] Open Ports:")
    if open_ports:
        for port, service in open_ports:
            print(f"[+] Port {port}/tcp OPEN ({service})")
            report_lines.append(f"    - {port}/tcp OPEN ({service})")
    else:
        print("[-] No common ports found open.")
        report_lines.append("    - None found")

    # ৪. Google Dorks জেনারেটর
    print("\n[*] Generating Bug Bounty Google Dorks...")
    dorks = generate_dorks(domain)
    report_lines.append("\n[4] Bug Bounty Google Dork Links:")
    for title, url in dorks.items():
        print(f"[+] {title}:\n    {url}")
        report_lines.append(f"    * {title}: {url}")

    # ৫. রিপোর্ট ফাইলে সেভ করা
    filename = f"recon_{domain.replace('.', '_')}.txt"
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write("\n".join(report_lines))
        print(f"\n[✔] Full report saved to: {filename}")
    except IOError as e:
        print(f"\n[!] Failed to save report: {e}")

if __name__ == "__main__":
    main()
