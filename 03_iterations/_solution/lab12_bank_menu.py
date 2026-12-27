# เฉลย LAB 12 · เมนูธนาคาร
balance = 1000

while True:
    choice = input("1=deposit 2=withdraw 3=balance 0=exit: ")
    if choice == "1":
        amount = int(input("Deposit: "))
        if amount > 0:
            balance = balance + amount
            print("Balance:", balance)
        else:
            print("Invalid amount")
    elif choice == "2":
        amount = int(input("Withdraw: "))
        if amount <= 0:
            print("Invalid amount")
        elif amount > balance:
            print("Not enough money")
        else:
            balance = balance - amount
            print("Balance:", balance)
    elif choice == "3":
        print("Balance:", balance)
    elif choice == "0":
        print("Goodbye")
        break                       # ทางออกเดียวของ while True
    else:
        print("Invalid choice")
