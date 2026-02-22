import random

ACCOUNTS_FILE = "Accounts.txt"
TRANSFERS_FILE = "Transfers.txt"

def load_accounts():
    accounts = {}
    open(ACCOUNTS_FILE, "a").close()  # ensure file exists
    for line in open(ACCOUNTS_FILE, "r"):
        line = line.strip()
        if line == "":
            continue
        parts = line.split(",")
        if len(parts) != 4:
            continue
        acc_no, user, pwd, bal = parts
        accounts[user] = {"account_number": acc_no, "password": pwd, "balance": float(bal)}
    return accounts

def save_accounts(accounts):
    f = open(ACCOUNTS_FILE, "w")
    for user, data in accounts.items():
        f.write(f"{data['account_number']},{user},{data['password']},{data['balance']}\n")
    f.close()

def register(accounts):
    user = input("Username: ")
    if user in accounts:
        print("Username exists")
        return
    pwd = input("Password: ")
    acc_no = str(random.randint(100000, 999999))
    accounts[user] = {"account_number": acc_no, "password": pwd, "balance": 0}
    save_accounts(accounts)
    print(f"Registered! Account number: {acc_no}")

def login(accounts):
    user = input("Username: ")
    pwd = input("Password: ")
    if user in accounts and accounts[user]["password"] == pwd:
        print(f"Welcome {user}")
        return user
    print("Invalid login")
    return None

def charge_balance(user, accounts):
    amt = input("Amount to charge: ")
    if not amt.isdigit() or int(amt) <= 0:
        print("Invalid amount")
        return
    amt = int(amt)
    accounts[user]["balance"] += amt
    save_accounts(accounts)
    open(TRANSFERS_FILE, "a").write(f"{accounts[user]['account_number']},charge,{amt}\n")
    print(f"New balance: {accounts[user]['balance']}")

def transfer_money(user, accounts):
    dest_acc = input("Destination account number: ")
    amt = input("Amount to transfer: ")
    if not amt.isdigit() or int(amt) <= 0:
        print("Invalid amount")
        return
    amt = int(amt)
    if accounts[user]["balance"] < amt:
        print("Insufficient balance")
        return
    dest_user = None
    for u, data in accounts.items():
        if data["account_number"] == dest_acc:
            dest_user = u
            break
    if not dest_user:
        print("Account not found")
        return
    accounts[user]["balance"] -= amt
    accounts[dest_user]["balance"] += amt
    save_accounts(accounts)
    open(TRANSFERS_FILE, "a").write(f"{accounts[user]['account_number']},{dest_acc},{amt}\n")
    print("Transfer done")

def main():
    accounts = load_accounts()
    current_user = None
    while True:
        if current_user is None:
            print("1. Register  2. Login  3. Exit")
            choice = input("Choose: ")
            if choice == "1":
                register(accounts)
            elif choice == "2":
                current_user = login(accounts)
            elif choice == "3":
                break
            else:
                print("Invalid")
        else:
            print("1. Balance  2. Charge  3. Transfer  4. Logout")
            choice = input("Choose: ")
            if choice == "1":
                print(f"Balance: {accounts[current_user]['balance']}")
            elif choice == "2":
                charge_balance(current_user, accounts)
            elif choice == "3":
                transfer_money(current_user, accounts)
            elif choice == "4":
                current_user = None
            else:
                print("Invalid")

main()