"""
🟡 LAB 21 · Statement กับ Expression                         (PDF หน้า 38–39)
ทำต่อจาก LAB 14 (ต้องรู้จัก def / return ก่อน)

Statement  = โค้ด 1 บรรทัดที่สั่งให้ Python ทำอะไรบางอย่าง
Expression = ชิ้นโค้ดที่คำนวณแล้วได้ "ค่า"
วิธีทดสอบ: เอาไปไว้ขวามือของ = ได้ไหม  ได้ = expression · ไม่ได้ = statement

ส่วน A · 🧑 แยกประเภท ตอบเป็นข้อความ "statement" หรือ "expression"

ส่วน B · 🧑 ทายว่าแต่ละโปรแกรม print อะไร (ห้ามรัน ตอบเป็นข้อความ หลายบรรทัดใช้ \n)

    # p1                     # p2                      # p3
    x = 10                   r = print("hi")           def double(n):
    x * 2                    print(r)                      return n * 2
    x + 1                                              n = 3
    print(x)                                           double(n)
                                                       print(n)

    # p4                                   # p5
    def double(n):                         def show(n):
        return n * 2                           print(n * 2)
    print(double(3) + double(4))           total = show(5)
                                           print(total)

ส่วน C · โค้ดข้างล่าง "คำนวณแล้วไม่ได้เก็บ" 3 จุด แก้ให้
    final_price = 120.0   (ลด 10% แล้วบวกค่าส่ง 30)
    add_vat(100)  ≈ 107.0 (บวก VAT 7%)
    แก้เฉพาะบรรทัดที่มี 💥 ห้ามพิมพ์ 120.0 ใส่ final_price ตรง ๆ

ตรวจ:  python check.py 21
"""
ANSWERS = {
    # ส่วน A: "statement" หรือ "expression"
    "x = 5": None,
    "x + 2": None,
    "x == 10": None,
    "y = x + 2": None,
    "x += 1": None,
    "len('hello') + 1": None,
    "'CS' * 2": None,
    # ส่วน B: ข้อความที่ print ออกมา
    "p1": None,
    "p2": None,
    "p3": None,
    "p4": None,
    "p5": None,
}

# ส่วน C
price = 100
price * 0.9            # 💥 ลด 10% แต่ผลหายไป
price + 30             # 💥 บวกค่าส่ง 30 แต่ผลหายไป
final_price = price
print("final_price =", final_price)


def add_vat(amount):
    amount * 1.07      # 💥 คำนวณแล้วไม่ได้ส่งค่ากลับ


print("add_vat(100) =", add_vat(100))
