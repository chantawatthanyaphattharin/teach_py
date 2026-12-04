# เฉลย LAB 19 · แบ่งงานเป็นฟังก์ชัน BMI (ห้ามใช้ if)
def bmi(weight_kg, height_cm):
    height_m = height_cm / 100
    return weight_kg / height_m ** 2


def bmi_rounded(weight_kg, height_cm):
    return round(bmi(weight_kg, height_cm), 1)


def is_normal(b):
    return 18.5 <= b < 23


def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


def days_in_february(year):
    return 28 + is_leap(year)          # True = 1, False = 0


def report(name, weight_kg, height_cm):
    b = bmi_rounded(weight_kg, height_cm)
    return "{}: BMI {:.1f} normal={}".format(name, b, is_normal(b))


print(report("Andy", 70, 175))
