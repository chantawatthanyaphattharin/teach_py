"""
🟢 LAB 04 · input() ให้ str เสมอ                           (PDF หน้า 56, ข้อ 8 · 12)

โปรแกรมนี้มีบั๊ก 3 จุด เพราะลืมว่า input() คืนค่าเป็น str เสมอ
แก้ให้รันแล้วได้ผลแบบนี้ (ป้อน 2566, 5, 2, 15.5)

    Gregorian year is 2023
    a + b = 7
    double price = 31.0

ตรวจ:  python check.py 4
"""
year = input("Enter year (B.E.): ")
print("Gregorian year is", year - 543)      # 💥 TypeError

a = input("a: ")
b = input("b: ")
print("a + b =", a + b)                      # 😵 ได้ 52 ไม่ใช่ 7

price = input("price: ")
print("double price =", price * 2)           # 😵 ได้ 15.515.5
