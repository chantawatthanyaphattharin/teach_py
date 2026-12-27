r"""
🟡 R07 · จำนวนวันในเดือน (ฟังก์ชันเรียกฟังก์ชัน + and + or) ⭐⭐⭐    LAB รวม บท 01 + 02

โจทย์
    รับเดือน (1–12) และปี ค.ศ. แล้วบอกว่าเดือนนั้นมีกี่วัน
        เดือน 4, 6, 9, 11 → 30 วัน
        เดือน 2           → 29 วันถ้าเป็นปีอธิกสุรทิน ไม่งั้น 28 วัน
        เดือนอื่น          → 31 วัน
        เดือนนอก 1–12     → พิมพ์ Invalid month
    ปีอธิกสุรทิน = (หาร 4 ลงตัว และ หาร 100 ไม่ลงตัว) หรือ หาร 400 ลงตัว

ต้องเขียน
    ฟังก์ชัน is_leap(year)               คืน True / False
    ฟังก์ชัน days_in_month(month, year)  คืนจำนวนวัน · เดือนผิดคืน 0 · ต้องเรียกใช้ is_leap

แผนผังการทำงาน (flow)
    main: month, year = รับค่า ──► days = days_in_month(month, year)
          days == 0 ? ── ใช่ → Invalid month   ไม่ใช่ → Days: ...

    days_in_month(month, year)
        month < 1 or month > 12 ? ─────────────── ใช่ → 0
        month == 2 ? ── ใช่ → is_leap(year) ? ── ใช่ → 29   ไม่ใช่ → 28
        month เป็น 4, 6, 9 หรือ 11 ? ──────────── ใช่ → 30
        นอกนั้น ──────────────────────────────────────→ 31

ตัวอย่าง
    ป้อน 2, 2024        ป้อน 4, 2023        ป้อน 13, 2023
        Days: 29            Days: 30            Invalid month

กติกา
    - is_leap ใช้ and และ or · days_in_month ใช้ if-elif-else และเรียก is_leap
    - ระวังกับดัก month == 4 or 6 ต้องเขียน month == ให้ครบทุกข้าง

ตรวจ:  python check.py r07
"""


def is_leap(year):
    pass  # TODO


def days_in_month(month, year):
    pass  # TODO


# ===== ส่วนหลัก =====
# TODO
