"""
🔴 LAB 19 · แบ่งงานเป็นฟังก์ชัน BMI (divide and conquer)       (PDF หน้า 43)

ปัญหาใหญ่ → แบ่งเป็นฟังก์ชันเล็ก แล้วให้ฟังก์ชันเรียกใช้กันเอง (ไม่เขียนสูตรซ้ำ)

  bmi(weight_kg, height_cm)        น้ำหนัก / (ส่วนสูงเมตร ** 2)      bmi(70, 175) ≈ 22.857
  bmi_rounded(weight_kg, height_cm) ปัดทศนิยม 1 ตำแหน่ง ต้องเรียก bmi   → 22.9
  is_normal(b)                     True ถ้า 18.5 <= b < 23
  is_leap(year)                    ปีอธิกสุรทิน (จาก LAB 09)
  days_in_february(year)           28 หรือ 29 ต้องเรียก is_leap
  report(name, weight_kg, height_cm) → "Andy: BMI 22.9 normal=True"
                                     ต้องเรียก bmi_rounded และ is_normal

🔥 ท้าทาย: ห้ามใช้ if ทั้งไฟล์ (คำใบ้: ย้อนดู LAB 03 ข้อ True + 1)

ตรวจ:  python check.py 19
"""


def bmi(weight_kg, height_cm):
    pass  # TODO


def bmi_rounded(weight_kg, height_cm):
    pass  # TODO


def is_normal(b):
    pass  # TODO


def is_leap(year):
    pass  # TODO


def days_in_february(year):
    pass  # TODO


def report(name, weight_kg, height_cm):
    pass  # TODO
