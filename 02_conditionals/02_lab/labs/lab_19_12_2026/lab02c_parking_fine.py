"""
🟢 LAB 02c · จอดรถเกินเวลา (if ทางเดียว)      ชุดเพิ่มเติม 2 จาก LAB 02 · 19 ธ.ค. 2026

ลานจอดรถให้จอดฟรี 2 ชั่วโมง ถ้าจอด "เกิน" 2 ชั่วโมง ปรับ 50 บาท

    ป้อน 3                  ป้อน 1.5
        Over time limit!        Fine: 0 baht
        Fine: 50 baht           Drive safely.
        Drive safely.

กติกา: ใช้ if ตัวเดียว ไม่ต้องใช้ else
       2 บรรทัดสุดท้ายต้องพิมพ์ทุกครั้ง

ตรวจ:  python check.py 2c
"""
hours = float(input("Parking hours: "))
fine = 0

# TODO: ถ้าจอดเกิน 2 ชั่วโมง ให้พิมพ์ Over time limit! และเปลี่ยน fine เป็น 50

print("Fine:", fine, "baht")
print("Drive safely.")
