# เฉลย LAB 07 · รวมเงื่อนไขด้วย and / or
ANSWERS = {
    "c1": "always",      # อายุ 10 จริงเพราะ < 60 · อายุ 70 จริงเพราะ > 18 ไม่มีใครหลุด
    "c2": "sometimes",   # จริงเฉพาะ 11
    "c3": "never",       # ไม่มีเลขที่น้อยกว่า 10 และมากกว่า 20 พร้อมกัน
    "c4": "always",      # x เป็น 5 และ 8 พร้อมกันไม่ได้ ต้องมีสักข้างที่จริง
    "c5": "sometimes",   # เท็จเมื่อ x เป็น 5 หรือ 8
}


def is_working_age(age):
    return age >= 18 and age <= 60


def should_picnic(temp, weather):
    is_warm = temp > 20
    is_sunny = weather == "sunny"
    return is_warm and is_sunny


def ticket_price(age, is_student):
    if age < 6 or age >= 60:
        return 0
    elif is_student and age <= 22:
        return 50
    else:
        return 100
