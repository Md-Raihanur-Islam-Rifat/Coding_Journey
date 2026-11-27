import time

secret_pin = input("Set a secret 4-digit PIN to test crecking: :").strip()

print("\n[+] Starting Brute-Force Attack using password.txt....\n")
time.sleep(5)

with open("password.txt", "r") as file:
	for line in file:
		guess = line.strip()
		print(f"[+]Trying PIN: , {guess}")
		time.sleep(0.5)
		
		if guess == secret_pin:
			print(f"\n[+] Boom! Password found: , {guess}")
			
			with open("cracked_pins.txt", "a") as log_file:
				log_file.write(f"Cracked PIN: {guess}\n")
			print("[+] Save Cracked PIN to cracked_pins.txt!")
			break
	else: 
		print("\n[-] Attack Failed: Password not found in wordlist.")
			 
