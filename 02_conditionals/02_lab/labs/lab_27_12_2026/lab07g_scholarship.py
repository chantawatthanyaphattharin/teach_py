"""
🔴 LAB 07g · ทุนการศึกษา (รวมทุกเรื่อง ⭐⭐⭐⭐⭐⭐ ยาก)      ชุดเพิ่มเติม 6 จาก LAB 07 · 27 ธ.ค. 2026

เรื่องราว
    เขียน 2 ฟังก์ชัน รับข้อมูลเหมือนกัน 4 ตัว
        gpa          เกรดเฉลี่ย 0.00–4.00
        income       รายได้ครอบครัวต่อเดือน (บาท)
        is_athlete   เป็นนักกีฬามหาวิทยาลัยไหม  (True / False)
        has_penalty  เคยถูกลงโทษทางวินัยไหม    (True / False)

    ส่วน A · can_apply(gpa, income, is_athlete, has_penalty)  คืน True ถ้าสมัครได้ ไม่งั้นคืน False
        ต้องเข้าแบบใดแบบหนึ่ง
            แบบเรียนดี   เกรดตั้งแต่ 3.50 และรายได้ไม่เกิน 30000
            แบบนักกีฬา  เป็นนักกีฬา และเกรดตั้งแต่ 2.50
        และไม่ว่าเข้าแบบไหน ต้องไม่เคยถูกลงโทษ

    ส่วน B · scholarship(gpa, income, is_athlete, has_penalty)  คืนเงินทุน (บาท)
        ลำดับ  กติกา                                                คืนค่า
          1    เกรดผิด (ต่ำกว่า 0 หรือเกิน 4)                         "invalid"
          2    สมัครไม่ได้                                           0
          3    สมัครได้ และเกรดตั้งแต่ 3.75 หรือรายได้ไม่เกิน 10000      20000
          4    สมัครได้ แต่ไม่เข้าข้อ 3                               10000

วิธีเริ่ม
    อย่าเขียนทุกอย่างในบรรทัดเดียวตั้งแต่แรก ตั้งชื่อให้แต่ละแบบก่อน (ดูทฤษฎี 7.7)
    แล้วค่อยเอาชื่อมารวมกัน ถ้าผลผิดก็ print ดูทีละชื่อได้

ตัวอย่าง
    can_apply(3.6, 25000, False, False)   → True     แบบเรียนดี
    can_apply(2.8, 90000, True, False)    → True     แบบนักกีฬา (ไม่ดูรายได้)
    can_apply(3.6, 50000, False, False)   → False    รายได้เกิน และไม่ใช่นักกีฬา
    can_apply(3.6, 25000, False, True)    → False    เคยถูกลงโทษ

    scholarship(3.8, 25000, False, False)  → 20000
    scholarship(3.6, 25000, False, False)  → 10000
    scholarship(3.9, 50000, False, False)  → 0
    scholarship(4.5, 5000, True, False)    → "invalid"

กติกา
    - ทั้งสองฟังก์ชันต้อง return ไม่ใช่ print
    - can_apply ใช้ทั้ง and และ or
    - scholarship ต้องเรียกใช้ can_apply (ไม่เขียนเงื่อนไขซ้ำ)

ตรวจ:  python check.py 7g
"""


def can_apply(gpa, income, is_athlete, has_penalty):
    pass  # TODO ส่วน A


def scholarship(gpa, income, is_athlete, has_penalty):
    pass  # TODO ส่วน B


# ลองเรียกดูผล (แก้หรือเพิ่มได้ตามใจ)
print("Good student:", scholarship(3.8, 25000, False, False))
print("Athlete:", scholarship(2.8, 90000, True, False))
print("Rich student:", scholarship(3.9, 50000, False, False))
