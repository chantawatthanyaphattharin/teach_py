# เฉลย LAB 13d · ส่งให้ครบตามที่ประกาศพารามิเตอร์ไว้ ไม่ขาด ไม่เกิน
def total_price(price, qty, shipping):
    return price * qty + shipping


def greet(name, greeting):
    return greeting + ", " + name + "!"


item_price = 150
amount = 2
fee = 40
customer = "Somsri"
word = "Sawasdee"

ANSWERS = {
    "total_price(item_price, amount, fee)": "ok",           # 3 พารามิเตอร์ ส่ง 3 ตัว
    "total_price(item_price, amount)": "missing",           # ขาด shipping
    "total_price(item_price, amount, fee, 20)": "too_many", # ส่ง 4 แต่ประกาศไว้ 3
    "greet(customer)": "missing",                           # ขาด greeting
    "greet(customer, word)": "ok",
    "greet()": "missing",                                   # ขาดทั้ง name และ greeting
}

bill = total_price(item_price, amount, fee)         # เติม fee → 150 × 2 + 40 = 340
message = greet(customer, word)                     # เติม word → "Sawasdee, Somsri!"
bill2 = total_price(item_price, 3, fee)             # ตัดตัวที่เกินออก → 150 × 3 + 40 = 490

print(bill)
print(message)
print(bill2)
