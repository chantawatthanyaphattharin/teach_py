# เฉลย LAB 13d · ส่งอาร์กิวเมนต์ให้ครบ ไม่ขาด ไม่เกิน
def rectangle_area(width, height):
    return width * height


def greet(name, greeting):
    return greeting + ", " + name + "!"


def total_price(price, qty, shipping):
    return price * qty + shipping


ANSWERS = {
    "rectangle_area(3, 4)": "ok",              # 2 พารามิเตอร์ ส่ง 2 ค่า
    "rectangle_area(3)": "missing",            # ขาด height
    "rectangle_area(3, 4, 5)": "too_many",     # takes 2 positional arguments but 3 were given
    "greet('Andy')": "missing",                # ขาด greeting
    "greet('Andy', 'Hi')": "ok",
    "total_price(100, 2)": "missing",          # ขาด shipping
    "total_price(100, 2, 50, 10)": "too_many", # ส่ง 4 แต่ประกาศไว้ 3
}

area = rectangle_area(6, 4)                    # เติม height = 4 → 24
message = greet("Somsri", "Sawasdee")          # เติม greeting → "Sawasdee, Somsri!"
bill = total_price(150, 2, 40)                 # ตัด 20 ที่เกินออก → 340

print(area)
print(message)
print(bill)
