"""
🟡 LAB 13d · ส่งอาร์กิวเมนต์ให้ครบ ไม่ขาด ไม่เกิน (ชุดวันที่ 15 ธ.ค. 2026 ข้อ 3)   (PDF หน้า 40–59 · ทฤษฎี T8)

ฟังก์ชัน 3 ตัวข้างล่างเขียนถูกแล้ว ห้ามแก้ def
ถ้าเรียกโดยส่งอาร์กิวเมนต์ไม่เท่ากับจำนวนพารามิเตอร์ Python จะพังด้วย TypeError

ส่วน A · 🧑 ทายว่าการเรียกแต่ละแบบจะเป็นอย่างไร ตอบด้วยรหัส (ทายในหัวก่อน ค่อยลองรันใน Python shell)
    "ok"        ส่งครบพอดี รันได้
    "missing"   ส่งขาด → TypeError: ... missing ... required positional argument
    "too_many"  ส่งเกิน → TypeError: ... takes ... positional arguments but ... were given

ส่วน B · โปรแกรมด้านล่างพัง แก้ "ตรงที่เรียกใช้" ให้ส่งอาร์กิวเมนต์ครบตามข้อมูลนี้
  area     ห้องกว้าง 6 เมตร ยาว 4 เมตร
  message  ทักทาย Somsri ด้วยคำว่า Sawasdee
  bill     ของราคา 150 บาท 2 ชิ้น ค่าส่ง 40 บาท (ไม่มีค่าอื่นแล้ว)

ตรวจ:  python check.py 13d
"""


def rectangle_area(width, height):
    return width * height


def greet(name, greeting):
    return greeting + ", " + name + "!"


def total_price(price, qty, shipping):
    return price * qty + shipping


ANSWERS = {
    "rectangle_area(3, 4)": None,
    "rectangle_area(3)": None,
    "rectangle_area(3, 4, 5)": None,
    "greet('Andy')": None,
    "greet('Andy', 'Hi')": None,
    "total_price(100, 2)": None,
    "total_price(100, 2, 50, 10)": None,
}

area = rectangle_area(6)                     # 💥
message = greet("Somsri")                    # 💥
bill = total_price(150, 2, 40, 20)           # 💥

print(area)
print(message)
print(bill)
