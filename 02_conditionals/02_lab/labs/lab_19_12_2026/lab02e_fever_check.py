"""
🟢 LAB 02e · วัดไข้ก่อนเข้าคลินิก (if ทางเดียว)      ชุดเพิ่มเติม 4 จาก LAB 02 · 19 ธ.ค. 2026

คลินิกให้ทุกคนนั่งห้องรอปกติ (General) แต่ถ้าอุณหภูมิ "ตั้งแต่" 37.5 องศาขึ้นไป ให้ไปห้องแยก (Isolation)

    ป้อน 38.2                          ป้อน 36.5
        High temperature!                  Room: General
        Room: Isolation                    Please wait for your queue.
        Please wait for your queue.

กติกา: ใช้ if ตัวเดียว ไม่ต้องใช้ else
       2 บรรทัดสุดท้ายต้องพิมพ์ทุกครั้ง

ตรวจ:  python check.py 2e
"""
temp = float(input("Body temperature: "))
room = "General"

# TODO: ถ้าอุณหภูมิตั้งแต่ 37.5 ให้พิมพ์ High temperature! และเปลี่ยน room เป็น "Isolation"

print("Room:", room)
print("Please wait for your queue.")
