"""
🟢 LAB 07c · ส่งฟรีไหม (or ⭐⭐ ง่าย)      ชุดเพิ่มเติม 2 จาก LAB 07 · 27 ธ.ค. 2026

เรื่องราว
    ร้านอาหารส่งฟรีให้ลูกค้าที่ผ่าน "ข้อใดข้อหนึ่ง" ก็พอ
        ข้อ 1  สั่งอาหารตั้งแต่ 500 บาทขึ้นไป
        ข้อ 2  เป็นสมาชิก (ตอบ yes)

    ส่งฟรี      → ค่าส่ง 0 บาท
    ไม่เข้าข้อไหนเลย → ค่าส่ง 40 บาท

    พิมพ์ค่าส่ง แล้วพิมพ์ยอดรวม (ค่าอาหาร + ค่าส่ง)

ตัวอย่าง
    ป้อน 600, no              ป้อน 200, yes             ป้อน 200, no
        Delivery: 0 baht          Delivery: 0 baht          Delivery: 40 baht
        Total: 600 baht           Total: 200 baht           Total: 240 baht

กติกา
    - ใช้ if-else ชุดเดียว และรวมสองข้อไว้ในเงื่อนไขเดียว
    - บรรทัด print ท้ายไฟล์ใช้ได้เลย ไม่ต้องแก้

ตรวจ:  python check.py 7c
"""
food = int(input("Food price: "))
member = input("Member? (yes/no): ")
delivery = None

# TODO: if-else กำหนดค่า delivery เป็น 0 หรือ 40

total = None        # TODO: ค่าอาหารรวมค่าส่ง

print("Delivery:", delivery, "baht")
print("Total:", total, "baht")
