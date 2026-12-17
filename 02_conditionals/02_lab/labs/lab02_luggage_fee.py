"""
🟢 LAB 02 · ค่าปรับกระเป๋าเกินน้ำหนัก (if ทางเดียว)            (PDF หน้า 11–12)

สายการบินให้โหลดกระเป๋าได้ไม่เกิน 25 กิโลกรัม ถ้า "เกิน" 25 คิดค่าปรับ 100 บาท

ป้อน 50                                ป้อน 20
    Overweight!                            Fee: 0 baht
    Fee: 100 baht                          Thank you for your business.
    Thank you for your business.

กติกา: ใช้ if ตัวเดียว ไม่ต้องใช้ else
       2 บรรทัดสุดท้ายต้องพิมพ์ทุกครั้ง ไม่ว่าจะเกินหรือไม่เกิน

ตรวจ:  python check.py 2
"""
weight = float(input("Luggage weight (kg): "))
fee = 0

# TODO: ถ้าน้ำหนักเกิน 25 ให้พิมพ์ Overweight! และเปลี่ยน fee เป็น 100

print("Fee:", fee, "baht")
print("Thank you for your business.")
