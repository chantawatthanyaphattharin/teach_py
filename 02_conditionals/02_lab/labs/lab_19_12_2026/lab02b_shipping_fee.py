"""
🟢 LAB 02b · ค่าส่งของออนไลน์ (if ทางเดียว)      ชุดเพิ่มเติม 1 จาก LAB 02 · 19 ธ.ค. 2026

ร้านค้าออนไลน์ส่งฟรี แต่ถ้ายอดซื้อ "ไม่เกิน" 300 บาท คิดค่าส่ง 40 บาท

    ป้อน 250                       ป้อน 800
        Small order!                   Shipping: 0 baht
        Shipping: 40 baht              Thank you for shopping.
        Thank you for shopping.

กติกา: ใช้ if ตัวเดียว ไม่ต้องใช้ else
       2 บรรทัดสุดท้ายต้องพิมพ์ทุกครั้ง

ตรวจ:  python check.py 2b
"""
total = float(input("Order total (baht): "))
shipping = 0

# TODO: ถ้ายอดซื้อไม่เกิน 300 ให้พิมพ์ Small order! และเปลี่ยน shipping เป็น 40

print("Shipping:", shipping, "baht")
print("Thank you for shopping.")
