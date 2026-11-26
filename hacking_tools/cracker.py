secret_number= "2568"

with open("password.txt", "r") as file:
	for line in file:
		guss = line.strip()
		print("Trying: ", guss)
		
		if guss == secret_number:
			print("[+] Boom! Password found: ", guss)
			break 
