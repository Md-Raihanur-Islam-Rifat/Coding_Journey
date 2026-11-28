# Password Strength Checker
# Author: Md Raihanur Islam Rifat

password = input("Enter a password to check: ")

if len(password) < 8:
    print("[-] Weak Password: Too short!")
elif password.isdigit() or password.isalpha():
    print("[-] Medium: Mix letters and numbers!")
elif password.isalnum():
    print("[-] Almost Strong: Add a special character (@, #, $, !, etc.)!")
else:
    print("[+] Strong Password!")

# আমি যা শিখলাম (What I Learned):
# ১. len() ফাংশন দিয়ে কোনো লেখার (string) ভেতরে মোট কয়টা অক্ষর আছে তা মাপা হয়।
# ২. .isdigit() চেক করে পাসওয়ার্ডের সবগুলোই শুধু সংখ্যা কি না, আর .isalpha() চেক করে সবগুলোই শুধু অক্ষর কি না।
# ৩. .isalnum() ফাংশনটি True দেয় যদি পাসওয়ার্ডে শুধু অক্ষর ও সংখ্যা থাকে (অর্থাৎ কোনো স্পেশাল ক্যারেক্টার না থাকে)।
# ৪. if-elif-else ব্লকে শর্তের সিরিয়াল বা ক্রম খুব গুরুত্বপূর্ণ: আগে দৈর্ঘ্য, তারপর অক্ষর/সংখ্যা, এবং শেষে স্পেশাল ক্যারেক্টার চেক করলে লজিক এরর বা বাগ হয় না।
