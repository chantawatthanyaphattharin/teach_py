# เฉลย LAB 03b · หาร 5 ลงตัว และตั๋วสวนสัตว์
num = int(input("Enter a number: "))

if num % 5 == 0:
    print("Divisible by 5.")
else:
    print("Not divisible by 5.")

age = int(input("Age: "))

if age >= 60:              # "ตั้งแต่ 60" รวม 60 ด้วย
    fee = 30
else:
    fee = 80

print("Zoo ticket:", fee, "baht")
