import pickle
import datetime

print(f"\n Time: {datetime.datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")


print("\n🏦 Welcome to State Bank of India 🏦\n")

# account class
class Account:
    def __init__(self,name,balance=0):
        self.name=name
        self.__balance=balance

    def getter(self):
        return self.__balance

    def deposit(self,amount):
        if amount >0:
            self.__balance+=amount
            print(f"deposite {amount}, New balance={self.__balance}")
        else:
            print("enter positive balance")
    def withdraw(self,amount):
        if amount <=0:
            print("Invalid Amount.")
        elif amount<=self.__balance:
            self.__balance-=amount
            print(f"Withdraw {amount}, Total balance remaining:{self.__balance}")
        else:
            print("Amount should be less than total balance.")
    def show_balance(self):
        print(f"Total balance is {self.__balance}")

# bank class
class Bank:
    def __init__(self,name):
        self.name=name
        self.account={}

    def create_account(self,name, opening_balance=0):
        account_id=len(self.account)+1
        new_acc= Account(name,opening_balance)
        self.account[account_id]=new_acc
        print("\n✅ Account created successfully!")
        print(f"👤 Account Holder : {name}")
        print(f"🏦 Account ID     : {account_id}")
        print(f"💰 Opening Balance: ₹{opening_balance}\n")

    def get_acc(self,account_id):
        if account_id in self.account:
            return self.account[account_id]
        else:
            print("Account is not found.")
            return None
    def withdraw(self,account_id,amount):
        account= self.get_acc(account_id)
        if account:
            account.withdraw(amount)
    def deposit(self,account_id,amount):
        account= self.get_acc(account_id)
        if account:
            account.deposit(amount)
    def show_balance(self,account_id):
        account= self.get_acc(account_id)
        if account:
            account.show_balance()

    def close_acc(self,account_id):
        self.account.pop(account_id)
        print(f"Account is closed.")
    def print_acc_details(self,account_id):
        account= self.get_acc(account_id)
        if account:
            print(f"\n👤Account Holder : {account.name}")
            print(f"🏦Account ID     : {account_id}")
            print(f"💰Account Balance: ₹{account.getter()}\n")

#         save data in file
def save_data(bank):
    with open("bank_data.txt", "wb") as file:
        pickle.dump(bank, file)

def load_data():
    try:
        with open("bank_data.txt", "rb") as file:
            bank = pickle.load(file)
            return bank
    except FileNotFoundError:
        return None



c = Bank("State Bank of India")

c = load_data()
if not c:
    c = Bank("State Bank of India")
    print("No previous data found. New bank created.")
else:
    print("✅ Loaded previous bank data successfully!")


# Menu section.
while True:
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Print Account Details")
    print("6.Close Account")

    option = int(input("Enter your choice (1-6): "))

    # create account
    if option == 1:
        name = input("Enter account holder name: ")
        opening_balance = float(input("Enter opening balance: "))
        c.create_account(name, opening_balance)
        save_data(c)

    elif option == 2:
        account_id = int(input("Enter account id: "))
        amount = float(input("Enter amount to deposit: "))
        c.deposit(account_id, amount)
        save_data(c)

    elif option == 3:
        account_id = int(input("Enter account id: "))
        amount = float(input("Enter amount to withdraw: "))
        c.withdraw(account_id, amount)
        save_data(c)

    elif option == 4:
        account_id = int(input("Enter account id: "))
        c.show_balance(account_id)
        save_data(c)

    elif option == 5:
        account_id = int(input("Enter account id: "))
        if account_id:
            c.print_acc_details(account_id)
        else:
            print("Account not found")
            break

    elif option == 6:
        account_id = int(input("Enter account id to close: "))
        c.close_acc(account_id)
        save_data(c)
        print("Account closed")
    else:
        print("❌ Invalid choice")

    again = input("\n Would you like to continue browsing our menu(yes/no):").lower()
    if again== "no" or again=="n":
        print("Thank you for visiting us🙏.")
        break
