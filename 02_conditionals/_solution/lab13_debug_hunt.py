# เฉลย LAB 13 · ล่าบั๊กเงื่อนไข 7 ตัว
def is_zero(n):
    if n == 0:                           # บั๊ก 1: = คือกำหนดค่า ต้องใช้ ==
        return True
    else:
        return False


def shipping(total):
    if total >= 500:
        return 0
    else:                                # บั๊ก 2: ลืม : หลัง else
        return 40


def shirt_size(height):
    if height >= 170:                    # บั๊ก 3: ต้องตรวจค่าที่เข้มกว่าก่อน
        return "L"
    elif height >= 150:
        return "M"
    else:
        return "S"


def is_vowel(letter):                    # บั๊ก 4: ต้องเขียน letter == ให้ครบทุกตัว
    if letter == "a" or letter == "e" or letter == "i" or letter == "o" or letter == "u":
        return True
    else:
        return False


def discount(total):
    rate = 0
    if total > 1000:
        rate = 10
    elif total > 500:                    # บั๊ก 5: if แยกกัน ทำให้ 10 ถูกทับด้วย 5
        rate = 5
    return rate


def can_drive(age, has_license):
    if age >= 18 and has_license:        # บั๊ก 6: ต้องครบทั้งสองอย่าง ใช้ and
        return True
    else:
        return False


def water_state(temp):
    if temp <= 0:                        # บั๊ก 7: ขอบเขตต้องรวม 0
        return "ice"
    elif temp >= 100:
        return "steam"
    else:
        return "water"
