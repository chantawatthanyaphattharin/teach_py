"""
🔴 LAB 13 · ล่าบั๊กเงื่อนไข 7 ตัว                              (รวมทั้งบท)

ไฟล์นี้มีบั๊ก 7 ตัว ฟังก์ชันละ 1 ตัว (SyntaxError 2 ตัว + บั๊กตรรกะ 5 ตัว)
ห้ามเขียนใหม่ทั้งหมด ให้แก้เฉพาะจุดที่ผิด แล้วจดในกระดาษว่าแต่ละตัวผิดเพราะอะไร

ผลที่ถูก
    is_zero(0) → True                   is_zero(3) → False
    shipping(500) → 0                   shipping(499) → 40          (ครบ 500 ส่งฟรี)
    shirt_size(175) → "L"               shirt_size(155) → "M"       shirt_size(140) → "S"
                                        (170 ขึ้นไป L · 150 ขึ้นไป M · นอกนั้น S)
    is_vowel("e") → True                is_vowel("b") → False       (สระ a e i o u)
    discount(1500) → 10                 discount(800) → 5           discount(300) → 0
                                        (เกิน 1000 ลด 10 · เกิน 500 ลด 5)
    can_drive(20, False) → False        can_drive(20, True) → True  (อายุ 18 ขึ้นไป และมีใบขับขี่)
    water_state(0) → "ice"              water_state(100) → "steam"  water_state(50) → "water"

ตรวจ:  python check.py 13
"""


def is_zero(n):
    if n = 0:
        return True
    else:
        return False


def shipping(total):
    if total >= 500:
        return 0
    else
        return 40


def shirt_size(height):
    if height >= 150:
        return "M"
    elif height >= 170:
        return "L"
    else:
        return "S"


def is_vowel(letter):
    if letter == "a" or "e" or "i" or "o" or "u":
        return True
    else:
        return False


def discount(total):
    rate = 0
    if total > 1000:
        rate = 10
    if total > 500:
        rate = 5
    return rate


def can_drive(age, has_license):
    if age >= 18 or has_license:
        return True
    else:
        return False


def water_state(temp):
    if temp < 0:
        return "ice"
    elif temp >= 100:
        return "steam"
    else:
        return "water"
