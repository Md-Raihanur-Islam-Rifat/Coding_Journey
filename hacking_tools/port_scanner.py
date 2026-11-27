import socket
import time

# গুরুত্বপূর্ণ পোর্ট এবং তাদের সার্ভিসের ডিকশনারি
common_ports = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    443: "HTTPS",
    3306: "MySQL",
    8080: "HTTP-Proxy"
}

print("=" * 45)
print("       PYTHON MINI-NMAP PORT SCANNER")
print("=" * 45)

target = input("Enter target domain or IP (e.g., scanme.nmap.org): ").strip()

try:
    # ডোমেইন নামকে IP অ্যাড্রেসে রূপান্তর করা
    target_ip = socket.gethostbyname(target)
    print(f"\n[*] Target: {target} ({target_ip})")
    print("[*] Scanning common ports...\n")
    start_time = time.time()

    open_ports = 0

    for port, service in common_ports.items():
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1.5)  # দ্রুত স্ক্যানের জন্য ১.৫ সেকেন্ড টাইমআউট

        result = s.connect_ex((target_ip, port))
        if result == 0:
            print(f"[+] Port {port:<5} ({service:<10}) -> OPEN")
            open_ports += 1
        s.close()

    total_time = time.time() - start_time
    print("\n" + "-" * 45)
    print(f"[+] Scan completed in {total_time:.2f} seconds.")
    print(f"[+] Total Open Ports Found: {open_ports}")
    print("-" * 45)

except socket.gaierror:
    print("\n[-] Error: Could not resolve hostname. Check the domain or internet connection.")
except KeyboardInterrupt:
    print("\n[!] Scan stopped by user.")

# ==========================================
# Project: Mini-Nmap Network Port Scanner (Project 5)
# Date: 27 Nov 2026
# What I Learned:
# 1. 'socket' মডিউল দিয়ে TCP কানেকশন (AF_INET, SOCK_STREAM) তৈরি করা
# 2. 'socket.gethostbyname()' দিয়ে ডোমেইন নাম থেকে আসল IP অ্যাড্রেস বের করা
# 3. 's.connect_ex()' দিয়ে পোর্ট খোলা (0) নাকি বন্ধ তা পরীক্ষা করা
# 4. 'dict.items()' লুপ ব্যবহার করে একসাথে পোর্ট নম্বর ও সার্ভিসের নাম পড়া
# 5. 'try-except' (socket.gaierror) দিয়ে ভুল ডোমেইন বা নেটওয়ার্ক এরর হ্যান্ডেল করা
# ==========================================
