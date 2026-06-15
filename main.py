import json
import random
import string
from pathlib import Path


class Bank:
    database = "data.json"
    data = []

    try:
        if Path(database).exists():
            with open(database, "r") as fs:
                data = json.load(fs)
        else:
            with open(database, "w") as fs:
                json.dump([], fs)

    except Exception as err:
        print(err)

    @classmethod
    def __update(cls):
        with open(cls.database, "w") as fs:
            json.dump(cls.data, fs, indent=4)

    @classmethod
    def __accountgenerator(cls):
        while True:
            account_no = ''.join(
                random.choices(
                    string.ascii_uppercase + string.digits,
                    k=8
                )
            )

            found = False

            for user in cls.data:
                if user["accountNo."] == account_no:
                    found = True
                    break

            if not found:
                return account_no

    def Createaccount(self):

        name = input("Enter your name: ")
        age = int(input("Enter your age: "))
        email = input("Enter your email: ")
        pin = input("Enter your 4 digit pin: ")

        if age < 18:
            print("Age must be 18 or above.")
            return

        if len(pin) != 4 or not pin.isdigit():
            print("PIN must be exactly 4 digits.")
            return

        for user in Bank.data:
            if user["email"] == email:
                print("Email already registered.")
                return

        info = {
            "name": name,
            "age": age,
            "email": email,
            "pin": int(pin),
            "accountNo.": Bank.__accountgenerator(),
            "balance": 0
        }

        Bank.data.append(info)
        Bank.__update()

        print("\nAccount created successfully!\n")

        for key, value in info.items():
            print(f"{key} : {value}")

    def Deposit(self):

        accnumber = input("Enter account number: ")
        pin = int(input("Enter PIN: "))

        userdata = [
            user for user in Bank.data
            if user["accountNo."] == accnumber and user["pin"] == pin
        ]

        if not userdata:
            print("Account not found.")
            return

        amount = int(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than 0.")
            return

        userdata[0]["balance"] += amount

        Bank.__update()

        print("Deposit successful.")
        print("Current Balance:", userdata[0]["balance"])

    def Withdraw(self):

        accnumber = input("Enter account number: ")
        pin = int(input("Enter PIN: "))

        userdata = [
            user for user in Bank.data
            if user["accountNo."] == accnumber and user["pin"] == pin
        ]

        if not userdata:
            print("Account not found.")
            return

        amount = int(input("Enter amount: "))

        if amount <= 0:
            print("Invalid amount.")
            return

        if amount > userdata[0]["balance"]:
            print("Insufficient balance.")
            return

        userdata[0]["balance"] -= amount

        Bank.__update()

        print("Withdrawal successful.")
        print("Current Balance:", userdata[0]["balance"])

    def Details(self):

        accnumber = input("Enter account number: ")
        pin = int(input("Enter PIN: "))

        userdata = [
            user for user in Bank.data
            if user["accountNo."] == accnumber and user["pin"] == pin
        ]

        if not userdata:
            print("Account not found.")
            return

        print("\nAccount Details\n")

        for key, value in userdata[0].items():
            if key != "pin":
                print(f"{key} : {value}")

    def Update(self):

        accnumber = input("Enter account number: ")
        pin = int(input("Enter PIN: "))

        userdata = [
            user for user in Bank.data
            if user["accountNo."] == accnumber and user["pin"] == pin
        ]

        if not userdata:
            print("Account not found.")
            return

        print("\n1. Name")
        print("2. PIN")
        print("3. Email")

        choice = int(input("Enter choice: "))

        if choice == 1:

            new_name = input("Enter new name: ")
            userdata[0]["name"] = new_name

        elif choice == 2:

            new_pin = input("Enter new 4 digit PIN: ")

            if len(new_pin) != 4 or not new_pin.isdigit():
                print("Invalid PIN.")
                return

            userdata[0]["pin"] = int(new_pin)

        elif choice == 3:

            new_email = input("Enter new email: ")

            userdata[0]["email"] = new_email

        else:
            print("Invalid choice.")
            return

        Bank.__update()

        print("Details updated successfully.")

    def DeleteAccount(self):

        accnumber = input("Enter account number: ")
        pin = int(input("Enter PIN: "))

        userdata = [
            user for user in Bank.data
            if user["accountNo."] == accnumber and user["pin"] == pin
        ]

        if not userdata:
            print("Account not found.")
            return

        Bank.data.remove(userdata[0])

        Bank.__update()

        print("Account deleted successfully.")


user = Bank()

while True:

    print("\n===== BANK MENU =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Details")
    print("5. Update")
    print("6. Delete Account")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        user.Createaccount()

    elif choice == 2:
        user.Deposit()

    elif choice == 3:
        user.Withdraw()

    elif choice == 4:
        user.Details()

    elif choice == 5:
        user.Update()

    elif choice == 6:
        user.DeleteAccount()

    elif choice == 7:
        print("Thank you for using our bank.")
        break

    else:
        print("Invalid choice.")