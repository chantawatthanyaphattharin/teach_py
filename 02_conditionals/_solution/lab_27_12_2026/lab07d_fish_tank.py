# เฉลย LAB 07d · ตู้ปลา ในช่วงหรือนอกช่วง (⭐⭐⭐)
temp = float(input("Temperature: "))
ph = float(input("pH: "))

# ส่วน A: "ในช่วง" ต้องผ่านขอบล่างและขอบบนพร้อมกัน → and
if temp >= 24 and temp <= 28:
    print("Temperature OK")
else:
    print("Check the heater!")

# ส่วน B: "นอกช่วง" หลุดข้างไหนก็ถือว่าหลุด → or
if ph < 6.5 or ph > 7.5:
    print("Change the water!")
else:
    print("pH OK")
