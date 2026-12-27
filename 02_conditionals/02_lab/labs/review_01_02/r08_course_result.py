r"""
🟡 R08 · ผลการเรียน (and + or + วงเล็บ) ⭐⭐⭐⭐                    LAB รวม บท 01 + 02

โจทย์ ตรวจตามลำดับ เข้าข้อไหนแล้วจบ
    1. คะแนนต่ำกว่า 0 หรือเกิน 100                              → "Invalid score"
    2. คะแนนตั้งแต่ 80 และ เข้าเรียนตั้งแต่ 80%                    → "Pass with honors"
    3. คะแนนตั้งแต่ 50 และ (เข้าเรียนตั้งแต่ 80% หรือ ส่งโปรเจกต์แล้ว) → "Pass"
    4. นอกนั้น                                                  → "Fail"

ต้องเขียน
    ฟังก์ชัน final_result(score, attendance, project_done)
        score         คะแนน (float)
        attendance    เปอร์เซ็นต์เข้าเรียน (float)
        project_done  ส่งโปรเจกต์แล้วไหม (True / False)

แผนผังการทำงาน (flow)
    main: รับ score, attendance, คำตอบ yes/no → project_done = (คำตอบ == "yes")
          พิมพ์ Result: + final_result(score, attendance, project_done)

    final_result
        score < 0 or score > 100 ? ────────────────────────────── ใช่ → "Invalid score"
        score >= 80 and attendance >= 80 ? ─────────────────────── ใช่ → "Pass with honors"
        score >= 50 and (attendance >= 80 or project_done) ? ───── ใช่ → "Pass"
        นอกนั้น ─────────────────────────────────────────────────────→ "Fail"

        ⚠️ ข้อ 3 ต้องมีวงเล็บ ไม่งั้น Python ทำ and ก่อน or ความหมายจะเปลี่ยน

ตัวอย่าง
    ป้อน 85, 90, no               ป้อน 85, 70, no       ป้อน 85, 70, yes
        Result: Pass with honors      Result: Fail          Result: Pass

ตรวจ:  python check.py r08
"""


def final_result(score, attendance, project_done):
    pass  # TODO


# ===== ส่วนหลัก =====
# TODO
