r"""
🟡 LAB 08 · ตัดตัวเลขทีละหลัก (while + // + %)                  (PDF หน้า 13–16)

รับจำนวนเต็มตั้งแต่ 0 ขึ้นไป แล้วพิมพ์ 3 บรรทัด
    Digits: มีกี่หลัก
    Sum of digits: ผลบวกของทุกหลัก
    Reversed: ตัวเลขกลับหลัง

    ป้อน 4321               ป้อน 1200               ป้อน 0
        Digits: 4               Digits: 4               Digits: 1
        Sum of digits: 10       Sum of digits: 3        Sum of digits: 0
        Reversed: 1234          Reversed: 21            Reversed: 0

เครื่องมือ (จากบท 01)
    n % 10    → หลักสุดท้าย        4321 % 10 = 1
    n // 10   → ตัดหลักสุดท้ายทิ้ง  4321 // 10 = 432
    ทำซ้ำจน n เหลือ 0

กติกา: ใช้ while · ห้ามแปลงเป็นข้อความ (ห้ามใช้ str() และ len())
       ระวัง 0 ต้องได้ 1 หลัก

ตรวจ:  python check.py 8
"""
n = int(input("Number: "))

digits = 0
digit_sum = 0
reversed_number = 0

# TODO: while ...

print("Digits:", digits)
print("Sum of digits:", digit_sum)
print("Reversed:", reversed_number)
