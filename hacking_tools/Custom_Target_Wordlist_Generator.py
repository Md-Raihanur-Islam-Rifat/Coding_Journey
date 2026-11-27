print("=== Custom Target Wordlist Generator ===")

# টার্গেটের তথ্য নেওয়া
name = input("Enter target's first name: ").strip().lower()
birth_year = input("Enter target's birth year (e.g., 2002): ").strip()
fav_num = input("Enter a favorite number (e.g., 123 or 786): ").strip()

# নামের প্রথম অক্ষর বড় হাতের করা (যেমন: rifat -> Rifat)
cap_name = name.capitalize()

# কমন কম্বিনেশনগুলোর লিস্ট তৈরি করা
passwords = [
    name + birth_year,
    cap_name + birth_year,
    name + "@" + birth_year,
    cap_name + "@" + birth_year,
    name + fav_num,
    cap_name + fav_num,
    name + "@" + fav_num,
    cap_name + "@" + fav_num,
    birth_year + name,
    name + "1234",
    cap_name + "1234",
    name + "@123",
    cap_name + "@123"
]

filename = f"{name}_wordlist.txt"

with open(filename, "w") as file:
    for pwd in passwords:
        file.write(pwd + "\n")

print(f"\n[+] Success! {len(passwords)} custom passwords saved to '{filename}'")

# ==========================================
# Project: Custom Wordlist Generator (Project 4)
# Date: 27 Nov 2026
# What I Learned:
# 1. String Concatenation (+) দিয়ে নাম, সাল ও সিম্বল জোড়া লাগিয়ে কাস্টম পাসওয়ার্ড তৈরি
# 2. .capitalize() ব্যবহার করে নামের প্রথম অক্ষর বড় হাতের (Title Case) করা
# 3. len() ফাংশন দিয়ে লিস্টে মোট কয়টি পাসওয়ার্ড তৈরি হলো তা গণনা করা
# 4. Write মোড ("w") ব্যবহার করে ডাইনামিক নামে (f"{name}_wordlist.txt") ফাইল সেভ করা
# ==========================================
