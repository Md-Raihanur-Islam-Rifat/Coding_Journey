# Web Endpoint & Path Checker
# Author: Md Raihanur Islam Rifat

import requests

# ১. ইউজারের কাছ থেকে টার্গেট URL এবং ওয়ার্ডলিস্ট ফাইলের পাথ নেওয়া
base_url = input("Enter Target URL (e.g., https://httpbin.org): ").strip()
wordlist_path = input("Enter Wordlist file path (e.g., wordlist.txt): ").strip()

# ২. শুরুতে http:// বা https:// না থাকলে অটোমেটিক যোগ করে নেওয়া
if not base_url.startswith("http://") and not base_url.startswith("https://"):
    base_url = "https://" + base_url

# ৩. শেষে যদি অতিরিক্ত '/' থাকে (যেমন: https://httpbin.org/), তা কেটে পরিষ্কার করা
base_url = base_url.rstrip("/")

print("\n[*] Scanning started on:", base_url)

# ৪. ফাইল খুলে প্রতিটি লাইন পড়া এবং এরর সামলানো
try:
    with open(wordlist_path, "r") as file:
        for line in file:
            word = line.strip()  # লাইনের শুরু ও শেষের অদৃশ্য স্পেস/এন্টার মুছে ফেলা
            
            # ফাঁকা লাইন থাকলে সেটি বাদ দিয়ে পরের লাইনে চলে যাওয়া
            if not word:
                continue
                
            full_url = base_url + "/" + word
            
            try:
                response = requests.get(full_url, timeout=5)
                if response.status_code == 200:
                    print("[+] Found (200):", full_url)
                elif response.status_code == 403:
                    print("[!] Forbidden (403):", full_url)
            except requests.exceptions.RequestException:
                print("[!] Connection failed for:", full_url)

except FileNotFoundError:
    print("[-] Error: Wordlist file not found! Check the file path again.")
except KeyboardInterrupt:
    print("\n[!] Scan stopped by user.")

# আমি যা শিখলাম (What I Learned):
# ১. .strip() দিয়ে ইনপুট বা ফাইলের লাইনের ভেতরে থাকা অদৃশ্য স্পেস ও নতুন লাইন (\n) পরিষ্কার করা হয়।
# ২. .rstrip("/") দিয়ে URL-এর শেষে থাকা অতিরিক্ত স্ল্যাশ বাদ দেওয়া হয়, যাতে দুটো স্ল্যাশ (//) হয়ে লিংক নষ্ট না হয়।
# ৩. try...except FileNotFoundError দিয়ে ফাইল না পাওয়া গেলে প্রোগ্রাম ক্র্যাশ না করে সুন্দর এরর মেসেজ দেখায়।
# ৪. KeyboardInterrupt ব্যবহার করলে স্ক্যান চলাকালীন Ctrl+C চাপলে কোনো লাল এরর ছাড়াই প্রোগ্রাম সুন্দরভাবে বন্ধ হয়।

# সিকিউরিটি কনসেপ্ট ও ডিফেন্স নোট (Security & Remediation Notes):
# ১. Web Endpoint Enumeration (অডিট): ওয়েবসাইটের মূল পেজে লিংক না থাকলেও সার্ভারে অনেক সময় পুরনো ব্যাকআপ ফাইল বা অ্যাডমিন প্যানেল (Unlinked Endpoints) থেকে যায়। HTTP স্ট্যাটাস কোড (200 OK, 403 Forbidden) চেক করে সেগুলো শনাক্ত করা যায়।
# ২. Security Hardening (সুরক্ষা): অপ্রয়োজনীয় ব্যাকআপ বা টেস্ট ফাইল সার্ভার থেকে মুছে ফেলতে হবে, সংবেদনশীল পেজে সঠিক Authentication ও Authorization বসাতে হবে এবং সার্ভার কনফিগারেশনে Directory Listing বন্ধ রাখতে হবে।
