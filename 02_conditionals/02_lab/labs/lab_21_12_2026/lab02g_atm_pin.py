"""
🟢 LAB 02g · ใส่รหัส ATM (if ทางเดียว)      ชุดเพิ่มเติม 6 จาก LAB 02 · 21 ธ.ค. 2026

ตู้ ATM ให้ใส่รหัสได้ 3 ครั้ง รหัสที่ถูกคือ 4321
ถ้ารหัสที่ป้อน "ไม่ตรงกับ" 4321 ให้พิมพ์ Wrong PIN! และลดจำนวนครั้งที่เหลือเป็น 2

    ป้อน 1111                       ป้อน 4321
        Wrong PIN!                      Tries left: 3
        Tries left: 2                   Please take your card.
        Please take your card.

กติกา: ใช้ if ตัวเดียว ไม่ต้องใช้ else
       2 บรรทัดสุดท้ายต้องพิมพ์ทุกครั้ง
       ห้ามแก้บรรทัด input() (ระวัง: input() ให้ str เสมอ)

ตรวจ:  python check.py 2g
"""
pin = input("PIN: ")
tries_left = 3

# TODO: ถ้ารหัสไม่ตรงกับ 4321 ให้พิมพ์ Wrong PIN! และเปลี่ยน tries_left เป็น 2

print("Tries left:", tries_left)
print("Please take your card.")
