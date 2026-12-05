# เฉลย LAB 21 · Statement กับ Expression
ANSWERS = {
    # ส่วน A: เอาไปไว้ขวามือของ = ได้ไหม
    "x = 5": "statement",             # y = (x = 5) → SyntaxError
    "x + 2": "expression",            # ได้ค่า 7 (ถ้า x = 5)
    "x == 10": "expression",          # ได้ค่า False
    "y = x + 2": "statement",         # คำสั่งกำหนดค่า ข้างในมี expression x + 2
    "x += 1": "statement",            # ย่อจาก x = x + 1 เป็นคำสั่ง ไม่ใช่ค่า
    "len('hello') + 1": "expression", # การเรียกฟังก์ชันก็เป็น expression ได้ค่า 6
    "'CS' * 2": "expression",         # ได้ค่า 'CSCS'
    # ส่วน B
    "p1": "10",                       # x * 2 และ x + 1 คำนวณแล้วไม่ได้เก็บ
    "p2": "hi\nNone",                 # print พิมพ์ hi แล้วคืนค่า None ให้ r
    "p3": "3",                        # double(n) คืน 6 แต่ไม่ได้เก็บ n ยังเป็น 3
    "p4": "14",                       # double(3) + double(4) = 6 + 8
    "p5": "10\nNone",                 # show พิมพ์ 10 แต่ไม่ได้ return จึงได้ None
}

# ส่วน C
price = 100
price = price * 0.9    # เก็บผลกลับเข้า price (หรือ price *= 0.9)
price = price + 30     # (หรือ price += 30)
final_price = price
print("final_price =", final_price)


def add_vat(amount):
    return amount * 1.07


print("add_vat(100) =", add_vat(100))
