# เฉลย LAB 02f · ค่าน้ำขั้นต่ำ
units = int(input("Water units: "))
bill = units * 10

if units < 10:
    print("Minimum charge applied.")
    bill = 100

print("Bill:", bill, "baht")
print("Pay before the 15th.")
