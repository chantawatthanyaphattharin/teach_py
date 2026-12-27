r"""
🟢 R02 · ราคาหลังลดสมาชิก (ฟังก์ชัน + if ทางเดียว) ⭐            LAB รวม บท 01 + 02

โจทย์
    ร้านลดราคา 100 บาท เมื่อซื้อตั้งแต่ 1000 บาทขึ้นไป  ไม่ถึงก็จ่ายเต็ม

ต้องเขียน
    ฟังก์ชัน final_price(price)   รับราคา → คืนราคาที่ต้องจ่าย

แผนผังการทำงาน (flow)
    main: price = รับราคา  ──►  pay = final_price(price)  ──►  พิมพ์ Pay: ...

    final_price(price)
        discount = 0                 ← ตั้งค่าปกติไว้ก่อน
        price >= 1000 ?
           ใช่ → discount = 100       ← เปลี่ยนเฉพาะตอนพิเศษ (ไม่ต้องมี else)
        return price - discount

ตัวอย่าง
    ป้อน 1500           ป้อน 999
        Pay: 1400 baht      Pay: 999 baht

กติกา
    - ในฟังก์ชันใช้ if ทางเดียว (ไม่มี else) แล้ว return
    - "ตั้งแต่ 1000" รวม 1000 ด้วย

ตรวจ:  python check.py r02
"""


def final_price(price):
    discount = 0
    # TODO: if ... เปลี่ยน discount เป็น 100
    return price - discount


# ===== ส่วนหลัก =====
# TODO: รับราคาเป็น int · เรียก final_price · พิมพ์ Pay: ... baht
