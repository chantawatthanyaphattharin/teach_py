"""
🟢 LAB 04c · ค่าส่งพัสดุตามน้ำหนัก (if-elif-else หลายทาง)      ชุดเพิ่มเติม 2 จาก LAB 04 · 21 ธ.ค. 2026

รับน้ำหนักพัสดุ (กิโลกรัม มีทศนิยมได้) แล้วคิดค่าส่ง
    น้อยกว่า 1 กก.               → 30 บาท
    ตั้งแต่ 1 แต่น้อยกว่า 5 กก.    → 60 บาท
    ตั้งแต่ 5 กก. ขึ้นไป           → 120 บาท
แล้วพิมพ์ค่าส่ง และ Thank you ปิดท้ายทุกครั้ง

    ป้อน 0.5                  ป้อน 1                    ป้อน 5
        Shipping: 30 baht         Shipping: 60 baht         Shipping: 120 baht
        Thank you                 Thank you                 Thank you

กติกา: ใช้ if-elif-else ชุดเดียว
       ครั้งนี้ไล่จาก "น้อยไปมาก" (ต่างจาก LAB 04 ที่ไล่จากมากไปน้อย)

ตรวจ:  python check.py 4c
"""
weight = float(input("Parcel weight (kg): "))

# TODO: เขียน if-elif-else แทนบรรทัด shipping = None ให้ shipping เป็น 30, 60 หรือ 120
shipping = None

print("Shipping:", shipping, "baht")
print("Thank you")
