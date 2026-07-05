balance = 1000
correct_pin = "1234"

def check_balance():
    print("Your current balance is:", balance)

def deposit():
    global balance
    amount = float(input("Enter amount to deposit: "))
    balance += amount
    print("Deposit successful.")
    print("Updated balance:", balance)

def withdraw():
    global balance
    amount = float(input("Enter amount to withdraw: "))
    if amount <= balance:
        balance -= amount
        print("Withdrawal successful.")
        print("Remaining balance:", balance)
    else:
        print("Insufficient balance.")
        
def atm():
    pin = input("Enter your 4-digit PIN: ")
    if pin != correct_pin:
        print("Incorrect PIN. Access Denied.")
        return
    while True:
        print("\n------ ATM MENU ------")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            check_balance()
        elif choice == 2:
            deposit()
        elif choice == 3:
            withdraw()
        elif choice == 4:
            print("Thank you for using the ATM.")
            break
        else:
            print("Invalid choice.")
atm()