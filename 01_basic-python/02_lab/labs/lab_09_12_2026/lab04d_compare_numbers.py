"""
🟢 LAB 04d · input() ให้ str เสมอ (ชุดเพิ่มเติม 3: เปรียบเทียบตัวเลข)   (PDF หน้า 56)

โปรแกรมนี้มีบั๊ก 3 จุด บางจุดไม่พัง แต่ได้ผลผิดเงียบ ๆ
a และ b เป็นจำนวนเต็ม ส่วนอุณหภูมิร่างกายมีทศนิยม
แก้ให้รันแล้วได้ผลแบบนี้ (ป้อน 10, 9, 36.6)

    a > b is True
    max = 10
    fever is False

ตรวจ:  python check.py 4d
"""
a = input("a: ")
b = input("b: ")
print("a > b is", a > b)                     # 😵 ป้อน 10 กับ 9 ได้ False ?!
print("max =", max(a, b))                    # 😵 ได้ 9 ?!

temp = int(input("body temperature: "))      # 💥 ValueError เมื่อป้อน 36.6
print("fever is", temp >= 37.5)
