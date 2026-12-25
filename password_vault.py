import json
import os
import time

def load_vault():
    if os.path.exists("vaultdata.json"):
        try:
            with open("vaultdata.json", "r") as f:
                return json.load(f)
        except:
            return{}
    else:
        return {}

def save_vault(vlt):
    with open("vaultdata.json", "w") as f:
        json.dump(vlt, f)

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

class Account:
    def __init__(self, password):
        self.password = password
        self.strength = pw_judge(password)
        self.added = time.strftime("%d, %b %Y. %H:%M")

    def to_dict(self):
        return {"password": self.password, "strength": self.strength,
                "added": self.added}

def main():

    vault = load_vault()

    while True:
        print("\n...The VAULT...")
        print("1. Add passwords")
        print("2. View passwords")
        print("3. Search for site")
        print("4. Quit")

        choice=input("Enter your choice(1,2,3):")

        if choice=="1":
            site = input("Enter site name: ")
            password = input("Enter password: ")
            account = Account(password)
            vault[site]=account.to_dict()
            vault[site]["id"]=str(len(vault)).zfill(3)
            save_vault(vault)
            print(f"your password for {site} has been saved. Strength: "
                  f"{vault[site]["strength"]} with the ID {vault[site]["id"]}")
        elif choice=="2":
            for site in vault:
                print(f"{vault[site]["id"]}{site} -> {vault[site]["strength"
                ]} (added on {vault[site]["added"]})")
        elif choice=="3":
            target = input("Enter site to search")
            if target in vault:
                print(f"{target}->{vault[target]["strength"]
                }. added on {vault[target]["added"]}")
            else:
                print("No entry on that site")
        elif choice == "4":
            print("Locking vault. Byee")
            break
        else:
            print("Invalid choice")

main()