# เฉลย LAB 18 · ล่าบั๊ก 7 ตัว
def circle_area(radius):
    pi = 3.14159
    area = pi * radius ** 2
    return area                          # บั๊ก 1: ลืม return


def to_int_sum(a_text, b_text):
    return int(a_text) + int(b_text)     # บั๊ก 2: ต้องแปลง str เป็น int


def average(a, b):
    return (a + b) / 2                   # บั๊ก 3: ต้องใส่วงเล็บ


def is_teen(age):
    return age >= 13 and age <= 19       # บั๊ก 4: ขอบเขตต้องรวม 13 และ 19


def full_name(first, last):              # บั๊ก 0: SyntaxError ลืม :
    return first + " " + last            # บั๊ก 5: ลืมช่องว่าง


def is_same(x, y):
    return abs(x - y) < 1e-9             # บั๊ก 6: ห้ามใช้ == กับ float
