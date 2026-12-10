"""
🟢 LAB 04c · input() ให้ str เสมอ (ชุดเพิ่มเติม 2: ร้านกาแฟ)   (PDF หน้า 56)

โปรแกรมนี้มีบั๊ก 3 จุด เพราะลืมว่า input() คืนค่าเป็น str เสมอ
จำนวนแก้วและเงินที่จ่ายเป็นจำนวนเต็ม ส่วนน้ำหนักเมล็ดกาแฟมีทศนิยม
แก้ให้รันแล้วได้ผลแบบนี้ (ป้อน 3, 500, 0.25)

    total price = 135
    change = 365
    beans in grams = 250.0

ตรวจ:  python check.py 4c
"""
cups = input("cups: ")
print("total price =", cups * 45)            # 😵 ได้ 333333... ไม่ใช่ 135

paid = input("paid: ")
print("change =", paid - cups * 45)          # 💥 TypeError

weight = input("coffee beans (kg): ")
print("beans in grams =", weight * 1000)     # 😵 ได้ 0.250.250.25... ยาวเหยียด
