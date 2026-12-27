r"""
🟡 R06 · BMI (2 ฟังก์ชัน ส่งผลของตัวหนึ่งไปให้อีกตัว) ⭐⭐⭐        LAB รวม บท 01 + 02

โจทย์
    รับน้ำหนัก (กก.) และส่วนสูง (ซม.) คำนวณ BMI แล้วบอกระดับ
        BMI = น้ำหนัก / (ส่วนสูงเป็นเมตร) ** 2
        ต่ำกว่า 18.5 → Underweight · ต่ำกว่า 23 → Normal · ต่ำกว่า 25 → Overweight · นอกนั้น → Obese

ต้องเขียน
    ฟังก์ชัน bmi(weight, height_cm)   คืนค่า BMI (ยังไม่ปัด)
    ฟังก์ชัน bmi_level(value)         รับค่า BMI → คืนระดับ

แผนผังการทำงาน (flow)
    main
        weight = รับน้ำหนัก   height = รับส่วนสูง
        value = bmi(weight, height)        ──►  height_cm / 100 → เมตร → คำนวณ → return
        พิมพ์ BMI: ปัดทศนิยม 1 ตำแหน่ง
        พิมพ์ Level: bmi_level(value)       ──►  ส่งผลของฟังก์ชันแรกเข้าฟังก์ชันที่สอง

    bmi_level(value)
        value < 18.5 ? ── ใช่ → "Underweight"
        value < 23   ? ── ใช่ → "Normal"
        value < 25   ? ── ใช่ → "Overweight"
        นอกนั้น            → "Obese"

ตัวอย่าง
    ป้อน 70, 175               ป้อน 50, 170
        BMI: 22.9                  BMI: 17.3
        Level: Normal              Level: Underweight

กติกา
    - bmi ไม่ต้องมี if (คำนวณแล้ว return) · bmi_level ใช้ if-elif-else
    - ปัดทศนิยมตอนพิมพ์ด้วย round(value, 1) แต่ส่งค่าเต็มเข้า bmi_level

ตรวจ:  python check.py r06
"""


def bmi(weight, height_cm):
    pass  # TODO


def bmi_level(value):
    pass  # TODO


# ===== ส่วนหลัก =====
# TODO
