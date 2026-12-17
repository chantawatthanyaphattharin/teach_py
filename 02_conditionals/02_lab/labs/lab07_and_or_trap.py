"""
🟡 LAB 07 · รวมเงื่อนไขด้วย and / or                          (PDF หน้า 31–33, 39)

ส่วน A · 🧑 ถ้า age, time และ x เป็นจำนวนเต็มอะไรก็ได้ แต่ละเงื่อนไขเป็นจริงเมื่อไหร่
         ตอบ "always" (จริงเสมอ)  "never" (ไม่มีวันจริง)  หรือ "sometimes" (แล้วแต่ค่า)
             c1   age < 60 or age > 18
             c2   time < 12 and time > 10
             c3   x < 10 and x > 20
             c4   x != 5 or x != 8
             c5   x != 5 and x != 8
         วิธีคิด: ลองแทนค่า 3 ตัว คือ น้อยมาก ๆ · ตรงกลาง · มากมาก ๆ

ส่วน B · ✍️ เขียน 3 ฟังก์ชัน
  is_working_age(age)          True ถ้าอายุ 18 ถึง 60 ปี (รวม 18 และ 60)  ไม่งั้น False
  should_picnic(temp, weather) True ถ้า temp มากกว่า 20 และ weather เป็น "sunny"  ไม่งั้น False
  ticket_price(age, is_student)
        ต่ำกว่า 6 ปี หรือ 60 ปีขึ้นไป           → 0
        เป็นนักเรียน และอายุไม่เกิน 22 ปี        → 50
        นอกนั้น                              → 100

ตรวจ:  python check.py 7
"""
ANSWERS = {
    "c1": None,
    "c2": None,
    "c3": None,
    "c4": None,
    "c5": None,
}


def is_working_age(age):
    pass  # TODO


def should_picnic(temp, weather):
    pass  # TODO


def ticket_price(age, is_student):
    pass  # TODO
