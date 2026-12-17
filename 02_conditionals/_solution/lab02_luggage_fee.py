# เฉลย LAB 02 · ค่าปรับกระเป๋าเกินน้ำหนัก
weight = float(input("Luggage weight (kg): "))
fee = 0

if weight > 25:
    print("Overweight!")
    fee = 100

print("Fee:", fee, "baht")
print("Thank you for your business.")
