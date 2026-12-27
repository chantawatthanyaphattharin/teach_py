# เฉลย R06 · BMI
def bmi(weight, height_cm):
    height_m = height_cm / 100
    return weight / height_m ** 2


def bmi_level(value):
    if value < 18.5:
        return "Underweight"
    elif value < 23:
        return "Normal"
    elif value < 25:
        return "Overweight"
    else:
        return "Obese"


# ===== ส่วนหลัก =====
weight = float(input("Weight (kg): "))
height = float(input("Height (cm): "))
value = bmi(weight, height)                # ผลของฟังก์ชันแรกเก็บในตัวแปร
print("BMI:", round(value, 1))
print("Level:", bmi_level(value))          # แล้วส่งต่อเข้าฟังก์ชันที่สอง
