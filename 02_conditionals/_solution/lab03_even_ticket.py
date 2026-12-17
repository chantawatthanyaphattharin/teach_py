# เฉลย LAB 03 · เลขคู่เลขคี่ และราคาตั๋ว
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Your number is even.")
else:
    print("Your number is odd.")

age = int(input("Age: "))

if age < 12:
    price = 50
else:
    price = 100

print("Ticket:", price, "baht")
