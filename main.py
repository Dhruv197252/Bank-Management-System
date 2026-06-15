import json
import random
import string
from pathlib import Path



class Bank:
    database='data.json'
    data = []
    try:
        if Path(database).exists():
            with open(database, 'r') as fs:
                data = json.load(fs)
        else:
            print("No database found, creating new one...")
    except Exception as err:
        print(err) 
        
    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            fs.write(json.dumps(Bank.data))
    
    @classmethod
    def __accountgenerator(cls):
        alphabets = random.choices(string.ascii_letters, k=3)
        numbers = random.choices(string.digits, k=3)
        special_characters = random.choices(string.punctuation, k=1)
        id = alphabets + numbers + special_characters
        random.shuffle(id)
        return ''.join(id)
        

    def Createaccount(self):
        info = {
            "name":input("Enter your name: "),
            "age":int(input("Enter your age: ")),
            "email":input("Enter your email: "),
            "pin":int(input("Enter your 4 number pin: ")),
            "accountNo.": Bank.__accountgenerator(),
            "balance": 0 
        }
        if info["age"] < 18 or len(str(info["pin"])) != 4:
            print("Cannot create an account.")
        else:
            print("Account created successfully.")
        for i in info:
            print(f"{i}:{info[i]}")
        print("Please note down your account details.")
        
        Bank.data.append(info)
        Bank.__update()
        
    def Deposit(self):
        accnumber = input("Enter your account number: ")
        pin = int(input("Enter your pin: "))
        
        userdata = [i for i in Bank.data if i['accountNo.']== accnumber and i['pin'] == pin]
        
        if userdata == False:
            print("Sorry, account not found.")
        else:
            amount = int(input("Enter the amount to deposit: "))
            if amount>10000 or amount <0:
                print("The amount should be between 0 and 10000.")
            else:
                userdata[0]['balance'] += amount
                Bank.__update()
                print("Amount deposited successfully!!!")


    def Withdraw(self):
        accnumber = input("Enter your account number: ")
        pin = int(input("Enter your pin: "))
        
        userdata = [i for i in Bank.data if i['accountNo.']== accnumber and i['pin'] == pin]
        
        if userdata == False:
            print("Sorry, account not found.")
        else:
            amount = int(input("Enter the amount to withdraw: "))
            if amount>userdata[0]['balance'] or amount <0:
                print("The amount should be between 0 and your balance.")
            else:
                userdata[0]['balance'] -= amount
                Bank.__update()
                print("Amount withdrawn successfully!!!")
                
    def Details(self):
        accnumber = input("Enter your account number: ")
        pin = int(input("Enter your pin: "))
        
        userdata = [i for i in Bank.data if i['accountNo.']== accnumber and i['pin'] == pin]
        print("Your account details are: \n\n")
        if userdata == False:
            print("Sorry, account not found.")
        else:
            for i in userdata[0]:
                print(f"{i}:{userdata[0][i]}")
                
    def Update(self):
        accnumber = input("Enter your account number: ")
        pin = int(input("Enter your pin: "))
        
        userdata = [i for i in Bank.data if i['accountNo.']== accnumber and i['pin'] == pin]
        
        if userdata == False:
            print("Sorry, account not found.")
        else:
            print("What do you want to update?")
            print("Press 1 for name")
            print("Press 2 for pin")
            print("Press 3 for email")
            check = int(input("Enter your choice: "))
            
            if check == 1:
                newname = input("Enter your new name: ")
                userdata[0]['name'] = newname
                Bank.__update()
                print("Name updated successfully!!!")
                
            if check == 2:
                newpin = int(input("Enter the new pin you want: "))
                if len(str(newpin)) != 4:
                    print("Pin should be a 4-digit number.")
                else:
                    userdata[0]['pin'] = newpin
                    Bank.__update()
                    print("Pin updated successfully!!!")
                    
            if check == 3:
                newemail = input("Enter your new email: ")
                userdata[0]['email'] = newemail
                Bank.__update()
                print("Email updated successfully!!!")
    
    def DeleteAccount(self):
        accNumber = input("Enter your account number: ")
        pin = int(input("Enter your pin: "))
        
        userdata = [i for i in Bank.data if i['accountNo.']== accNumber and i['pin'] == pin]
        if userdata == False:
            print("Sorry, account not found.")  
        else:
            Bank.data.remove(userdata[0])
            Bank.__update()
            print("Account deleted successfully!!!")

user = Bank()
print("Press 1 for creating an account")
print("Press 2 for depositing money")
print("Press 3 for withdrawing money")
print("Press 4 for details")
print("Press 5 for updating details")
print("Press 6 for deleting account")

check = int(input("Enter your choice: "))

if check == 1:
    user.Createaccount()
    
if check == 2:
    user.Deposit()

if check == 3:
    user.Withdraw()
    
if check == 4:
    user.Details()
    
if check == 5:
    user.Update()
    
if check == 6:
    user.DeleteAccount()