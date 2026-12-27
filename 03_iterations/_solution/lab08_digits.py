# เฉลย LAB 08 · ตัดตัวเลขทีละหลัก
n = int(input("Number: "))

digits = 0
digit_sum = 0
reversed_number = 0

if n == 0:                       # 0 ไม่เข้าลูป while ข้างล่าง แต่มี 1 หลัก
    digits = 1

while n > 0:
    last = n % 10                # หลักสุดท้าย
    digits = digits + 1
    digit_sum = digit_sum + last
    reversed_number = reversed_number * 10 + last   # ดันของเดิมไปทางซ้าย แล้วต่อหลักใหม่ท้าย
    n = n // 10                  # ตัดหลักสุดท้ายทิ้ง (ทำให้ลูปจบได้)

print("Digits:", digits)
print("Sum of digits:", digit_sum)
print("Reversed:", reversed_number)
