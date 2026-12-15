"""
🟡 LAB 13d · ส่งให้ครบตามที่ประกาศพารามิเตอร์ไว้ ไม่ขาด ไม่เกิน (ชุดวันที่ 15 ธ.ค. 2026 ข้อ 3)   (PDF หน้า 40–59 · ทฤษฎี T8)

ฟังก์ชันประกาศพารามิเตอร์ไว้กี่ตัว ตอนเรียกต้องส่งค่าหรือตัวแปรเข้าไป "เท่านั้นตัวพอดี"
    ส่งขาด → TypeError: ... missing ... required positional argument
    ส่งเกิน → TypeError: ... takes ... positional arguments but ... were given

ฟังก์ชัน 2 ตัวและตัวแปรข้างล่างเขียนถูกแล้ว ห้ามแก้ def และห้ามแก้ตัวแปรที่ประกาศไว้

ส่วน A · 🧑 ทายว่าการเรียกแต่ละแบบเป็นอย่างไร ตอบด้วยรหัส "ok" "missing" หรือ "too_many"
         (นับพารามิเตอร์ใน def แล้วเทียบกับจำนวนค่าที่ส่ง ทายในหัวก่อน ค่อยลองใน Python shell)

ส่วน B · โปรแกรมพัง 3 บรรทัด แก้ "ตรงที่เรียกฟังก์ชัน" ให้ส่งครบ โดยใช้ตัวแปรที่ประกาศไว้
  bill     ราคา item_price  จำนวน amount  ค่าส่ง fee
  message  ทักทาย customer ด้วยคำใน word
  bill2    ราคา item_price  จำนวน 3 ชิ้น (ส่งค่า 3 ตรง ๆ)  ค่าส่ง fee

ตรวจ:  python check.py 13d
"""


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
    "total_price(item_price, amount, fee)": None,
    "total_price(item_price, amount)": None,
    "total_price(item_price, amount, fee, 20)": None,
    "greet(customer)": None,
    "greet(customer, word)": None,
    "greet()": None,
}

bill = total_price(item_price, amount)              # 💥
message = greet(customer)                           # 💥
bill2 = total_price(item_price, 3, fee, fee)        # 💥

print(bill)
print(message)
print(bill2)
