"""
🟢 LAB 02d · ส่วนลดสมาชิก (if ทางเดียว)      ชุดเพิ่มเติม 3 จาก LAB 02 · 19 ธ.ค. 2026

ซื้อของ "ตั้งแต่" 1000 บาทขึ้นไป ได้ส่วนลด 100 บาท

    ป้อน 1500                 ป้อน 200
        Member discount!          Discount: 0 baht
        Discount: 100 baht        Pay: 200 baht
        Pay: 1400 baht

กติกา: ใช้ if ตัวเดียว ไม่ต้องใช้ else
       2 บรรทัดสุดท้ายต้องพิมพ์ทุกครั้ง

ตรวจ:  python check.py 2d
"""
total = int(input("Total (baht): "))
discount = 0

# TODO: ถ้าซื้อตั้งแต่ 1000 บาท ให้พิมพ์ Member discount! และเปลี่ยน discount เป็น 100

print("Discount:", discount, "baht")
print("Pay:", total - discount, "baht")
