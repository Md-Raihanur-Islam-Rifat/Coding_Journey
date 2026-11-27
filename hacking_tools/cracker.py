Python
import time

# ইউজারের কাছ থেকে টার্গেট পিন ইনপুট নেওয়া
secret_pin = input("Set a secret 4-digit PIN to test cracking: ").strip()

print("\n[*] Starting Brute-Force Attack using passwords.txt...\n")
time.sleep(1)

with open("passwords.txt", "r") as file:
    for line in file:
        guess = line.strip()
        print(f"[*] Trying PIN: {guess}")
        time.sleep(0.5)

        if guess == secret_pin:
            print(f"\n[+] BOOM! Password Cracked: {guess}")

            # ক্র্যাক হওয়া পিনটি লগ ফাইলে সেভ করা (Append মোডে)
            with open("cracked_pins.txt", "a") as log_file:
                log_file.write(f"Cracked PIN: {guess}\n")

            print("[+] Saved to cracked_pins.txt!")
            break
    else:
        print("\n[-] Attack Failed: Password not found in wordlist.")

# ==========================================
# Project: Automated PIN Cracker (Project 3)
# Date: 27 Nov 2026
# What I Learned:
# 1. 'with open("file", "r")' ব্যবহার করে নিরাপদে ফাইল পড়া (যা কাজ শেষে নিজেই file.close() করে দেয়)
# 2. 'for line in file' লুপ দিয়ে Wordlist থেকে এক লাইন এক লাইন করে পাসওয়ার্ড পড়া
# 3. 'line.strip()' দিয়ে প্রতি লাইনের শেষের অদৃশ্য Enter (\n) পরিষ্কার করা
# 4. 'time.sleep()' ব্যবহার করে রিয়েলিস্টিক টাইম ডিলে যোগ করা
# 5. 'for ... else' লজিক: পুরো লুপে break না ঘটলে (পাসওয়ার্ড না মিললে) else অংশ চালানো
# 6. Append মোড ("a") ও f-string ব্যবহার করে ফলাফল নতুন লাইনে (\n) লগ ফাইলে সেভ করা
# ==========================================
