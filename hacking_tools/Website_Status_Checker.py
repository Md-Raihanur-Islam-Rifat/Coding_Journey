# Simple Web Recon & Status Checker
# Author: Md Raihanur Islam Rifat

import requests

url = input("Enter URL (e.g., google.com): ")

# ইউজার http:// বা https:// না দিলে অটোমেটিক https:// যোগ করে নেবে
if not url.startswith("http://") and not url.startswith("https://"):
    url = "https://" + url

response = requests.get(url)

print("[+] Target URL:", url)
print("[+] Status Code:", response.status_code)
print("[+] Server Info:", response.headers.get("Server"))

# আমি যা শিখলাম (What I Learned):
# ১. requests.get(url) দিয়ে ব্রাউজার ছাড়াই পাইথন দিয়ে কোনো ওয়েবসাইটে রিকোয়েস্ট পাঠানো হয়।
# ২. response.status_code দিয়ে সার্ভারের অবস্থা জানা যায় (যেমন: 200 মানে চালু আছে, 404 মানে পেজ নেই)।
# ৩. response.headers.get("Server") দিয়ে ওয়েবসাইটটি কোন সার্ভারে চলছে (যেমন Apache, Nginx, Cloudflare) তা বের করা যায়।
# ৪. .startswith() দিয়ে চেক করা যায় কোনো লেখার শুরুতে নির্দিষ্ট শব্দ আছে কি না, যা ইউজারের ইনপুট ভুল হওয়া থেকে প্রোগ্রামকে বাঁচায়।
