# เฉลย LAB 08e · ถอนเงินตู้ ATM (if ซ้อน if ⭐⭐⭐⭐)
balance = 5000
pin = input("PIN: ")

if pin == "2580":                                      # ด่าน 1 (เทียบเป็นข้อความ)
    amount = int(input("Amount: "))
    if amount > 0 and amount % 100 == 0:               # ด่าน 2
        if amount <= balance:                          # ด่าน 3 (ถอนหมดบัญชีได้ จึงใช้ <=)
            balance = balance - amount
            print("Please take your cash:", amount, "baht")
            print("Balance:", balance, "baht")
        else:
            print("Not enough money.")
    else:
        print("Amount must be more than 0 and a multiple of 100.")
else:
    print("Wrong PIN.")

print("Thank you for using our ATM.")
