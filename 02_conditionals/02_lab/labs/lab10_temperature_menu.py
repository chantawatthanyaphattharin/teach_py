"""
🟡 LAB 10 · แปลงอุณหภูมิตามหน่วยที่ผู้ใช้เลือก (Live Demo)         (PDF หน้า 42)

รับอุณหภูมิ แล้วถามว่าเป็นหน่วย C หรือ F จากนั้นแปลงเป็นอีกหน่วย
    Fahrenheit = 9 / 5 * Celsius + 32
    Celsius    = (Fahrenheit - 32) * 5 / 9

ป้อน 25, C     → 25.0 C = 77.0 F
ป้อน 77, F     → 77.0 F = 25.0 C
ป้อน 100, c    → 100.0 C = 212.0 F        (พิมพ์ตัวเล็กก็ต้องได้)
ป้อน 25, K     → Error: unknown unit

กติกา: ทศนิยม 1 ตำแหน่งทั้งสองค่า ใช้ format แบบ {:.1f}
       หน่วยอื่นทุกแบบต้องขึ้นข้อความ Error ห้ามคำนวณ

ตรวจ:  python check.py 10
"""
value = float(input("Temperature: "))
unit = input("Unit (C/F): ")

# TODO: if-elif-else 3 ทาง
