"""
🔴 LAB 18 · ล่าบั๊ก 7 ตัว                                      (รวมทั้งบท)

ไฟล์นี้มีบั๊ก 7 ตัว (SyntaxError 1 ตัว + บั๊กตรรกะ 6 ตัว)
ห้ามเขียนใหม่ทั้งหมด ให้แก้เฉพาะจุดที่ผิด แล้วจดในกระดาษว่าแต่ละตัวผิดเพราะอะไร

ผลที่ถูก
    circle_area(2)            → 12.56636
    to_int_sum("5", "2")      → 7
    average(4, 6)             → 5.0
    is_teen(13), is_teen(19)  → True, True     is_teen(12), is_teen(20) → False, False
    full_name("Jon", "Snow")  → "Jon Snow"
    is_same(0.1 * 3, 0.3)     → True           is_same(1, 1.1) → False

ตรวจ:  python check.py 18
"""


def circle_area(radius):
    pi = 3.14159
    area = pi * radius ** 2


def to_int_sum(a_text, b_text):
    return a_text + b_text


def average(a, b):
    return a + b / 2


def is_teen(age):
    return age > 13 and age < 19


def full_name(first, last)
    return first + last


def is_same(x, y):
    return x == y
