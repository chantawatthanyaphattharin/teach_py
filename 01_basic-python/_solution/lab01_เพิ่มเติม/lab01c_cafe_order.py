# เฉลย LAB 01c · ตั้งชื่อตัวแปรให้ถูกกฎ (ชุดเพิ่มเติม 2: ร้านกาแฟ)
ANSWERS = {
    "price$": "symbol",          # มี $
    "1st_order": "digit",        # ขึ้นต้นด้วยตัวเลข
    "cup size": "space",         # มีช่องว่าง
    "from": "keyword",           # คำสงวนของ Python (ใช้ใน from ... import ...)
    "cafeName": "ok",            # camelCase ถูกกฎ แต่ Python นิยม snake_case มากกว่า
    "Menu_count": "ok",
}

# ชื่อใหม่ตั้งเองได้ ขอให้ถูกกฎ สื่อความหมาย และเป็น snake_case เช่น
price = 45                   # หรือ price_baht
first_order = "latte"        # หรือ order_1
cup_size = "L"               # หรือ size
from_city = "CNX"            # หรือ origin
cafeName = "Brew"            # ถูกอยู่แล้ว
Menu_count = 12              # ถูกอยู่แล้ว
menu_count = 15              # คนละตัวกับ Menu_count เพราะ Python แยกตัวเล็ก-ใหญ่

print(price, first_order, cup_size, from_city, cafeName, Menu_count, menu_count)
