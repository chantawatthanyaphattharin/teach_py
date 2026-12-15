"""
🟡 LAB 13c · หลายพารามิเตอร์ ส่งหลายตัวแปร (ชุดวันที่ 15 ธ.ค. 2026 ข้อ 2)   (PDF หน้า 40–59 · ทฤษฎี T8)

ตัวอย่าง (ไม่ใช่โจทย์)
    def say(greeting, name):              ← ประกาศพารามิเตอร์ 2 ตัว คั่นด้วย ,
        return greeting + " " + name

    word = "Hello"
    friend = "Bank"
    msg = say(word, friend)               ← ส่งตัวแปร 2 ตัว → greeting ได้ "Hello", name ได้ "Bank"
    msg2 = say("Hi", friend)              ← ส่งค่ากับตัวแปรผสมกันได้ → greeting ได้ "Hi", name ได้ "Bank"

    ตัวที่ 1 ที่ส่ง → พารามิเตอร์ตัวที่ 1 · ตัวที่ 2 → ตัวที่ 2 · ต้องส่งให้ครบทุกตัวที่ประกาศไว้

ส่วน A · ประกาศฟังก์ชัน 3 ตัว (ชื่อและพารามิเตอร์ตามนี้ เรียงตามลำดับนี้) และ return ผล
  rectangle_area(width, height)        พื้นที่สี่เหลี่ยม                rectangle_area(4, 2.5)        → 10.0
  full_name(first, last)               ชื่อ เว้นวรรค 1 ช่อง นามสกุล       full_name("Somchai", "Jaidee") → "Somchai Jaidee"
  total_price(price, qty, shipping)    ราคา × จำนวน + ค่าส่ง             total_price(120, 3, 40)       → 400

ส่วน B · ประกาศตัวแปรก่อน แล้วส่งตัวแปรเข้าไปในฟังก์ชัน
  1. ประกาศ room_width = 5 และ room_length = 3.2
     area = เรียก rectangle_area ส่งตัวแปร room_width และ room_length เข้าไป
  2. ประกาศ first_name = "Malee" และ last_name = "Suksai"
     name = เรียก full_name ส่งตัวแปร first_name และ last_name เข้าไป
  3. ประกาศ book_price = 89 และ books = 4
     bill = เรียก total_price ส่งตัวแปร book_price, books และค่าส่ง 35 (ส่งเป็นค่าตรง ๆ)
  4. print area, name, bill

ส่วน C · 🧑 ตอนเรียกในส่วน B พารามิเตอร์ข้างในฟังก์ชันได้ค่าอะไร ตอบใน ANSWERS (พิมพ์ค่าเอง)

ตรวจ:  python check.py 13c
"""

# ส่วน A
# TODO: ประกาศฟังก์ชัน rectangle_area


# TODO: ประกาศฟังก์ชัน full_name


# TODO: ประกาศฟังก์ชัน total_price


# ส่วน B
# TODO


# ส่วน C
ANSWERS = {
    "rectangle_area(room_width, room_length) → width ได้ค่า": None,
    "rectangle_area(room_width, room_length) → height ได้ค่า": None,
    "full_name(first_name, last_name) → last ได้ค่า": None,
    "total_price(book_price, books, 35) → shipping ได้ค่า": None,
}
