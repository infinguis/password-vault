def pw_judge(pw):

    hasdigits=any(p.isdigit() for p in pw)
    hasupper=any(p.isupper() for p in pw)
    hassymbol=any(not p.isalnum() for p in pw)

    if len(pw) >= 12 and hasupper and hassymbol and hasdigits:
        return "Strong"
    elif len(pw) >= 8:
        return "Okay"
    else:
        return "Weak"

def main():

    vault = {}

    while True:
        print("\n...The VAULT...")
        print("1. Add passwords")
        print("2. View passwords")
        print("3. Quit")

        choice=input("Enter your choice(1,2,3):")

        if choice=="1":
            site = input("Enter site name: ")
            password = input("Enter password: ")
            strength = pw_judge(password)
            vault[site] = {"password":password, "strength":strength}
            print(f"your password for {site} has been saved. Strength: "
                  f"{vault[site]["strength"]}")
        elif choice=="2":
            for site in vault:
                print(f"{site} -> {vault[site]["strength"]}")
        elif choice=="3":
            print("Locking vault. Byee")
            break
        else:
            print("Invalid choice")