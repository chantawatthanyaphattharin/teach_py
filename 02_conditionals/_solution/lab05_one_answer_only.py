# เฉลย LAB 05 · ทำไมพิมพ์สองคำตอบ?
ANSWERS = {
    "lines_38": 2,   # hot จาก if แรก และ nice จาก else ของ if ที่สอง
    "lines_15": 1,   # cold
    "lines_28": 1,   # nice
}

temp = float(input("Temperature: "))

if temp >= 35:
    print("hot")
elif temp < 20:      # เปลี่ยน if เป็น elif ทั้งหมดจึงเป็นชุดเดียวกัน
    print("cold")
else:
    print("nice")
