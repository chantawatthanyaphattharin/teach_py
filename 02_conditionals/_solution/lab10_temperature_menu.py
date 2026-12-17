# เฉลย LAB 10 · แปลงอุณหภูมิตามหน่วยที่ผู้ใช้เลือก
value = float(input("Temperature: "))
unit = input("Unit (C/F): ")

if unit == "C" or unit == "c":
    result = 9 / 5 * value + 32
    print("{:.1f} C = {:.1f} F".format(value, result))
elif unit == "F" or unit == "f":
    result = (value - 32) * 5 / 9
    print("{:.1f} F = {:.1f} C".format(value, result))
else:
    print("Error: unknown unit")
