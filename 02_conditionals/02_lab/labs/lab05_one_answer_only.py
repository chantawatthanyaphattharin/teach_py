"""
🟢 LAB 05 · ทำไมพิมพ์สองคำตอบ? (if แยกกัน กับ elif)             (PDF หน้า 24, 36)

โปรแกรมข้างล่างควรบอกสภาพอากาศแค่คำเดียว แต่บางอุณหภูมิกลับพิมพ์ 2 บรรทัด 😵

ส่วน A · 🧑 อ่านโค้ด "ก่อนแก้" แล้วทายว่าพิมพ์กี่บรรทัด
         ตอบเป็นตัวเลขใน ANSWERS  (คำตอบนี้ไม่เปลี่ยนแม้แก้โค้ดแล้ว)
             temp = 38  ·  temp = 15  ·  temp = 28

ส่วน B · ✍️ แก้โค้ดให้พิมพ์แค่คำเดียวเสมอ
             35 ขึ้นไป     → hot
             ต่ำกว่า 20    → cold
             นอกนั้น      → nice

ตรวจ:  python check.py 5
"""
ANSWERS = {
    "lines_38": None,
    "lines_15": None,
    "lines_28": None,
}

temp = float(input("Temperature: "))

if temp >= 35:
    print("hot")
if temp < 20:
    print("cold")
else:
    print("nice")
