# เฉลย LAB 02d · ส่วนลดสมาชิก
total = int(input("Total (baht): "))
discount = 0

if total >= 1000:
    print("Member discount!")
    discount = 100

print("Discount:", discount, "baht")
print("Pay:", total - discount, "baht")
