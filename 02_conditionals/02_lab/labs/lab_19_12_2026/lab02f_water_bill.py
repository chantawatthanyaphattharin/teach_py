"""
🟢 LAB 02f · ค่าน้ำขั้นต่ำ (if ทางเดียว)      ชุดเพิ่มเติม 5 จาก LAB 02 · 19 ธ.ค. 2026

ค่าน้ำหน่วยละ 10 บาท แต่ถ้าใช้ "ไม่ถึง" 10 หน่วย เก็บขั้นต่ำ 100 บาท

    ป้อน 4                         ป้อน 25
        Minimum charge applied.        Bill: 250 baht
        Bill: 100 baht                 Pay before the 15th.
        Pay before the 15th.

กติกา: ใช้ if ตัวเดียว ไม่ต้องใช้ else
       2 บรรทัดสุดท้ายต้องพิมพ์ทุกครั้ง

ตรวจ:  python check.py 2f
"""
units = int(input("Water units: "))
bill = units * 10

# TODO: ถ้าใช้ไม่ถึง 10 หน่วย ให้พิมพ์ Minimum charge applied. และเปลี่ยน bill เป็น 100

print("Bill:", bill, "baht")
print("Pay before the 15th.")
