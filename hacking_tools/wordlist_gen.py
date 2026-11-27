print("[+] Generating 10,000 4-digit PINs...")

with open("pin_wordlist.txt", "w") as file:
	for num in range(10000):
		pin = f"{num:04d}"
		file.write(pin + "\n")
		
print("[+] Done! All 10,000 PINs saved to pin_wordlist.txt")
