"""
🔴 LAB 07f · ยืมโน้ตบุ๊กห้องสมุด (and + or + not ในเงื่อนไขเดียว ⭐⭐⭐⭐⭐)      ชุดเพิ่มเติม 5 จาก LAB 07 · 27 ธ.ค. 2026

เรื่องราว
    เขียนฟังก์ชัน can_borrow(role, has_card, has_fine) คืน True ถ้ายืมได้ ไม่งั้นคืน False
        role       ประเภทผู้ใช้ เป็นข้อความ "student" "staff" หรือ "guest"
        has_card   พกบัตรมาไหม     (True / False)
        has_fine   ค้างค่าปรับไหม    (True / False)

    ยืมได้ต้องครบทั้ง 3 ข้อ
        ข้อ 1  เป็นนักศึกษา (student) หรือ เจ้าหน้าที่ (staff)
        ข้อ 2  พกบัตรมา
        ข้อ 3  ไม่ค้างค่าปรับ

ของใหม่ในข้อนี้
    - เงื่อนไขเดียวมีทั้ง and และ or  Python ทำ and ก่อน or เสมอ
      ถ้าอยากให้ส่วนไหนคิดก่อน ต้องบอกด้วยวงเล็บ ( )
    - has_card และ has_fine เป็น True/False อยู่แล้ว ใช้เป็นเงื่อนไขได้เลย ไม่ต้องเขียน == True

ตัวอย่าง
    can_borrow("student", True, False)   → True
    can_borrow("staff", True, False)     → True
    can_borrow("student", False, False)  → False    ไม่ได้พกบัตร
    can_borrow("staff", True, True)      → False    ค้างค่าปรับ
    can_borrow("guest", True, False)     → False    ไม่ใช่นักศึกษาหรือเจ้าหน้าที่

กติกา
    - ฟังก์ชันต้อง return ไม่ใช่ print
    - ใช้ทั้ง and และ or

ตรวจ:  python check.py 7f
"""


def can_borrow(role, has_card, has_fine):
    pass  # TODO


# ลองเรียกดูผล (แก้หรือเพิ่มได้ตามใจ)
print("student, card, no fine:", can_borrow("student", True, False))
print("student, no card:", can_borrow("student", False, False))
print("guest, card, no fine:", can_borrow("guest", True, False))
