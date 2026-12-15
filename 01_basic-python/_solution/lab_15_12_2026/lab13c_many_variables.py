# เฉลย LAB 13c · หลายพารามิเตอร์ ส่งหลายตัวแปร
# ส่วน A
def rectangle_area(width, height):
    return width * height


def full_name(first, last):
    return first + " " + last


def total_price(price, qty, shipping):
    return price * qty + shipping


# ส่วน B
room_width = 5
room_length = 3.2
area = rectangle_area(room_width, room_length)    # width = 5, height = 3.2 → 16.0

first_name = "Malee"
last_name = "Suksai"
name = full_name(first_name, last_name)           # first = "Malee", last = "Suksai"

book_price = 89
books = 4
bill = total_price(book_price, books, 35)         # ตัวแปร 2 ตัว + ค่า 1 ค่า = ครบ 3 → 391

print(area, name, bill)

# ส่วน C
ANSWERS = {
    "rectangle_area(room_width, room_length) → width ได้ค่า": 5,
    "rectangle_area(room_width, room_length) → height ได้ค่า": 3.2,
    "full_name(first_name, last_name) → last ได้ค่า": "Suksai",
    "total_price(book_price, books, 35) → shipping ได้ค่า": 35,
}
