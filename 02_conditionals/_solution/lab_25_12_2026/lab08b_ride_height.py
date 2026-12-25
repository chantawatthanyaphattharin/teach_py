# เฉลย LAB 08b · เครื่องเล่นรถไฟเหาะ (if ซ้อน if ⭐)
height = float(input("Height (cm): "))

if height >= 120:                        # ด่าน 1: "ตั้งแต่ 120" จึงใช้ >= (120 พอดีได้เล่น)
    print("You can ride.")
    age = int(input("Age: "))            # ถามอายุเฉพาะคนที่ผ่านด่าน 1
    if age < 12:                         # ด่าน 2 อยู่ข้างในด่าน 1 (เยื้อง 8 ช่อง)
        print("Kid price: 50 baht")
    else:
        print("Adult price: 100 baht")
else:
    print("Too short to ride.")

print("Have fun!")                       # ไม่เยื้อง = ทำทุกครั้ง
