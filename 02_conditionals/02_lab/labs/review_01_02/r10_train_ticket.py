r"""
🔴 R10 · 🏆 ตู้ตั๋วรถไฟฟ้า (รวมทุกอย่าง) ⭐⭐⭐⭐⭐                    LAB รวม บท 01 + 02

โจทย์
    ค่าโดยสารตามจำนวนสถานี
        น้อยกว่า 1 สถานี → ไม่ถูกต้อง · 1–3 → 16 บาท · 4–6 → 23 บาท · 7–10 → 30 บาท · มากกว่า 10 → 42 บาท
    ส่วนลด (ตรวจตามลำดับ)
        อายุต่ำกว่า 14 หรือ ตั้งแต่ 60 ขึ้นไป  → 50%
        เป็นนักศึกษา และ อายุไม่เกิน 23       → 20%
        นอกนั้น                             → 0%
    ราคาจ่าย = ค่าโดยสาร - ค่าโดยสาร * ส่วนลด // 100

ต้องเขียน
    base_fare(stations)                         คืนค่าโดยสาร · น้อยกว่า 1 สถานีคืน 0
    discount_rate(age, is_student)               คืน 50, 20 หรือ 0
    final_fare(stations, age, is_student)        คืนราคาจ่าย · สถานีผิดคืน 0 · ต้องเรียก 2 ฟังก์ชันข้างบน

ส่วนหลัก
    รับ stations (int), age (int), คำตอบนักศึกษา yes/no
    ถ้าสถานีผิด  → Invalid number of stations
    ไม่งั้นพิมพ์ 3 บรรทัด
        Base fare: 23 baht
        Discount: 50%
        Pay: 12 baht

แผนผังการทำงาน (flow)
                          ┌──► base_fare(stations) ── stations < 1 ? → 0
    main ──► final_fare ──┤                           <= 3 → 16 · <= 6 → 23 · <= 10 → 30 · else 42
       ▲                  └──► discount_rate(age, is_student)
       │                         age < 14 or age >= 60 → 50
       │                         is_student and age <= 23 → 20
       │                         else → 0
       └── fare == 0 ? → Invalid   ไม่ใช่ → พิมพ์ Base fare / Discount / Pay

ตัวอย่าง
    ป้อน 5, 10, no          ป้อน 8, 20, yes          ป้อน 0, 20, no
        Base fare: 23 baht      Base fare: 30 baht       Invalid number of stations
        Discount: 50%           Discount: 20%
        Pay: 12 baht            Pay: 24 baht

ตรวจ:  python check.py r10
"""
# TODO: เขียนฟังก์ชันทั้ง 3 ตัว แล้วเขียนส่วนหลัก
