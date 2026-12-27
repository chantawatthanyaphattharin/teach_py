r"""
🟢 R03 · ตัดเกรด (ฟังก์ชัน + if-elif-else) ⭐                   LAB รวม บท 01 + 02

โจทย์
    รับคะแนน แล้วบอกเกรด
        ตั้งแต่ 80 → A    ตั้งแต่ 70 → B    ตั้งแต่ 60 → C    ตั้งแต่ 50 → D    ต่ำกว่า 50 → F

ต้องเขียน
    ฟังก์ชัน grade(score)   รับคะแนน → คืนเกรด "A" ถึง "F"

แผนผังการทำงาน (flow)
    main: score = รับคะแนน ──► พิมพ์ Grade: + grade(score)

    grade(score)   ตรวจจากบนลงล่าง เจอข้อแรกที่จริงแล้วจบ
        score >= 80 ? ── ใช่ → "A"
             │ ไม่ใช่
        score >= 70 ? ── ใช่ → "B"
             │ ไม่ใช่
        score >= 60 ? ── ใช่ → "C"
             │ ไม่ใช่
        score >= 50 ? ── ใช่ → "D"
             │ ไม่ใช่
            "F"

ตัวอย่าง
    ป้อน 85          ป้อน 62          ป้อน 49
        Grade: A         Grade: C         Grade: F

กติกา
    - ในฟังก์ชันใช้ if-elif-else ชุดเดียว เรียงจากเกรดสูงไปต่ำ
    - คะแนนมีทศนิยมได้ รับด้วย float(input(...))

ตรวจ:  python check.py r03
"""


def grade(score):
    pass  # TODO: if score >= 80: return "A" · elif ... · else: return "F"


# ===== ส่วนหลัก =====
# TODO: รับคะแนนเป็น float · พิมพ์ Grade: ตามด้วยผลของ grade(score)
