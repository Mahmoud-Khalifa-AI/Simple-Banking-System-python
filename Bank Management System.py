import json
import os

FILE_NAME="bank_data.json"

# ============= Load / Save Data ===============

def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME,"r")as file:
            return json.load(file)
    return {}
    

def save_data(data):
    with open(FILE_NAME,"w")as file:
        json.dump(data, file,indent=4)

# ========== Core Function ===========


def create_account(accounts):
    acc_id = input("Enter new account ID: ")

    if acc_id in accounts:
        print("Account already exists!")
        return
    
    name = input("Enter Your Name: ")
    password = input("Create Password: ")

    accounts[acc_id]={
        "name" :name,
        "password":password,
        "balance":0,
        "transactions":[]
    }

    print("Account Created successfully!")


def login(accounts):
    acc_id = input("Enter account ID: ")
    password = input("Enter Password: ")

    if acc_id in accounts and accounts[acc_id]["password"] ==password:
        print(f"Welcome {accounts[acc_id]["name"]}")
        user_menu(accounts,acc_id)
    else:
        print("Invalid Login!")   


def deposit(accounts,acc_id):
    amount = float(input("Enter deposit amount: "))

    accounts[acc_id]["balance"] +=amount         
    accounts[acc_id]["transactions"].append(f"Deposited {amount}")
    print("Deposit successful.")

def withdraw(accounts,acc_id):
    amount = float(input("Enter withdraw amount: "))   

    if amount <= accounts[acc_id]["balance"]:
        accounts[acc_id]["balance"]-=amount
        accounts[acc_id]["transactions"].append(f"Withdraw {amount}")
        print("Withdraw successful.")
    else:
        print("Insufficient balance.")

def transfer(accounts,acc_id):
    target_id=input("Enter target account ID: ")
    amount = float(input("Enter amount: "))            

    if target_id not in accounts:
        print("Target account not Found")
        return
    if amount > accounts[acc_id]["balance"]:
        print("Not enough balance")
        return 
    
    accounts[acc_id]["balance"] -=amount
    accounts[target_id]["balance"] +=amount

    accounts[acc_id]["transactions"].append(f"Transferred {amount} to {target_id}")
    accounts[target_id]["transactions"].append(f"Received {amount} to {acc_id}")

    print("Transfer successful.")


def check_balance(accounts,acc_id):
    print(f"Balance:{accounts[acc_id]["balance"]}")


def show_transaction(accounts,acc_id):
    print("\n Transactions: ")
    for t in accounts[acc_id]["transactions"]:
        print("-",t)


# ========== User Menu ==========

def user_menu(accounts,acc_id):
    while True:
        print("\n ==== Bank Menu ====")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Transfer")
        print("4. Check Balance")
        print("5. Transactions")
        print("6. Logout")

        choice= input("Choose : ")

        if choice == "1":
            deposit(accounts,acc_id)
        elif choice == "2":
            withdraw(accounts,acc_id)
        elif choice == "3":
            transfer(accounts,acc_id)     
        elif choice == "4":
            check_balance(accounts,acc_id)
        elif choice == "5":
            show_transaction(accounts,acc_id)
        elif choice == "6":
            break
        else:
            print("Invalid choice")

# ========= Main Program ==========
 
accounts = load_data()   

while True :
    print("\n===== Main Menu =====")
    print("1. Create Account")
    print("2. Login")
    print("3. Exit")

    choice = input("Choose : ")

    if choice == "1":
        create_account(accounts)
        save_data(accounts)
    elif choice == "2":
        login(accounts)
        save_data(accounts)
    elif choice == "3":
        save_data(accounts)
        print("GoodBye!")
        break
    else:
        print("Invalid Choice") 
                
