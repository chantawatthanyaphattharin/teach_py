r"""
🟢 R04 · สมัครสอบใบขับขี่ (ฟังก์ชัน 2 พารามิเตอร์ + and) ⭐⭐        LAB รวม บท 01 + 02

โจทย์
    สมัครสอบได้เมื่อ อายุตั้งแต่ 18 ปี "และ" ผ่านการอบรมแล้ว

ต้องเขียน
    ฟังก์ชัน can_apply(age, trained)
        age      อายุ (int)
        trained  ผ่านอบรมแล้วไหม (True / False)
        คืน "Can apply" หรือ "Cannot apply"

แผนผังการทำงาน (flow)
    main
        age = รับอายุ
        answer = รับคำตอบ yes / no
        trained = (answer == "yes")        ← ได้ True หรือ False
        พิมพ์ can_apply(age, trained)       ← ส่ง 2 ค่าตามลำดับ age → age, trained → trained

    can_apply(age, trained)
        age >= 18  and  trained ?          ← ต้องจริงทั้งคู่
           /                \
         ใช่                 ไม่ใช่
     "Can apply"        "Cannot apply"

ตัวอย่าง
    ป้อน 20, yes          ป้อน 17, yes          ป้อน 30, no
        Can apply             Cannot apply          Cannot apply

กติกา
    - ในฟังก์ชันใช้ if-else และ and
    - แปลงคำตอบ yes/no เป็น True/False ในส่วนหลัก แล้วส่งเข้าฟังก์ชัน

ตรวจ:  python check.py r04
"""


def can_apply(age, trained):
    pass  # TODO


# ===== ส่วนหลัก =====
# TODO: รับอายุ · รับคำตอบ yes/no · trained = answer == "yes" · พิมพ์ผล
