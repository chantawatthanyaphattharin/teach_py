"""
🔴 LAB 14 · ค่าไฟขั้นบันได                                    (รวมทั้งบท)

ยิ่งใช้มาก หน่วยที่เกินยิ่งแพง (อัตราสมมติ)
    หน่วยที่ 1–50          หน่วยละ 3 บาท
    หน่วยที่ 51–150        หน่วยละ 4 บาท
    หน่วยที่ 151 ขึ้นไป     หน่วยละ 5 บาท
อัตราใหม่ใช้กับ "หน่วยที่เกิน" เท่านั้น ไม่ใช่ทุกหน่วย
    เช่น ใช้ 60 หน่วย = 50 × 3 + 10 × 4 = 190 บาท

1) electric_bill(units)
       คืนค่าไฟก่อนลด  ถ้า units ติดลบ ให้คืนข้อความ "invalid"

2) final_bill(units, is_member)
       เรียก electric_bill มาใช้ ห้ามเขียนสูตรค่าไฟซ้ำ
       ค่าไฟเกิน 500 บาท: สมาชิกลด 10%  คนทั่วไปลด 5%
       ไม่เกิน 500 บาท: ไม่ลด
       ถ้า units ติดลบ ให้คืน "invalid" เหมือนกัน

    electric_bill(60) → 190             electric_bill(200) → 800
    final_bill(200, True) → 720.0       final_bill(200, False) → 760.0
    final_bill(60, True) → 190

ตรวจ:  python check.py 14
"""


def electric_bill(units):
    pass  # TODO


def final_bill(units, is_member):
    pass  # TODO
