r"""
🟢 R01 · เลขคู่หรือเลขคี่ (ฟังก์ชัน + if-else) ⭐               LAB รวม บท 01 + 02

โจทย์
    รับตัวเลข 1 ตัว แล้วบอกว่าเป็นเลขคู่ (even) หรือเลขคี่ (odd)

ต้องเขียน
    ฟังก์ชัน even_or_odd(n)   รับตัวเลข n → คืนข้อความ "even" หรือ "odd"

แผนผังการทำงาน (flow)
    ┌─────────────────────────────┐
    │ ส่วนหลัก (main)              │
    │ 1. num = รับตัวเลขจากผู้ใช้      │
    │ 2. result = even_or_odd(num) │──── ส่ง num เข้าไป ───┐
    │ 4. พิมพ์ผล                    │◄─── ได้ "even"/"odd" ─┐│
    └─────────────────────────────┘                      ││
                                     ┌───────────────────┘▼
                                     │ 3. even_or_odd(n)
                                     │        n % 2 == 0 ?
                                     │        /         \
                                     │      ใช่          ไม่ใช่
                                     │   return "even"  return "odd"

ตัวอย่าง
    ป้อน 7            ป้อน 10
        7 is odd          10 is even

กติกา
    - ในฟังก์ชันใช้ if-else และ return (ห้าม print ห้าม input ในฟังก์ชัน)
    - ส่วนหลักรับค่า เรียกฟังก์ชัน แล้ว print

ตรวจ:  python check.py r01
"""


def even_or_odd(n):
    pass  # TODO: if n % 2 == 0 ... return "even" / else return "odd"


# ===== ส่วนหลัก =====
# TODO 1: num = int(input("Number: "))
# TODO 2: result = even_or_odd(num)
# TODO 3: print(num, "is", result)
