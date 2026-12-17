# เฉลย LAB 04 · ไฟแบตเตอรี่ 3 สี
battery_level = int(input("Battery level: "))

if battery_level > 20:
    print("Green")
elif battery_level > 10:      # มาถึงตรงนี้แปลว่าไม่เกิน 20 แน่นอน
    print("Yellow")
else:
    print("Red")

print("Have a nice day")      # ไม่เยื้อง = อยู่นอก if ทำทุกครั้ง
