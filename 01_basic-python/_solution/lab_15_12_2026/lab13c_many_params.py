# เฉลย LAB 13c · ฟังก์ชันที่มีหลายพารามิเตอร์
def rectangle_area(width, height):
    return width * height


def full_name(first, last):
    return first + " " + last


def total_price(price, qty, shipping):
    return price * qty + shipping


floor = rectangle_area(5, 3.2)          # width=5, height=3.2 → 16.0
student = full_name("Malee", "Suksai")  # first="Malee", last="Suksai"
bill = total_price(89, 4, 35)           # price=89, qty=4, shipping=35 → 391

print(floor, student, bill)
