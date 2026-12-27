r"""
🔴 R09 · ร้านกาแฟ (3 ฟังก์ชันทำงานร่วมกัน) ⭐⭐⭐⭐                  LAB รวม บท 01 + 02

โจทย์
    ราคาตามขนาด   "S" 45 บาท · "M" 55 บาท · "L" 65 บาท · ขนาดอื่น ไม่รู้จัก
    ส่วนลด         เป็นสมาชิก "และ" มีคูปอง → 20%
                   เป็นสมาชิก "หรือ" มีคูปอง อย่างใดอย่างหนึ่ง → 10%
                   ไม่มีทั้งคู่ → 0%
    ราคาจ่าย       ราคา - ราคา * ส่วนลด // 100   (ใช้ // ให้ได้จำนวนเต็ม)

ต้องเขียน
    base_price(size)                          คืนราคาตามขนาด · ขนาดไม่รู้จักคืน 0
    discount_percent(is_member, has_coupon)    คืน 20, 10 หรือ 0
    final_price(size, is_member, has_coupon)   คืนราคาจ่าย · ขนาดไม่รู้จักคืน 0
                                               ต้องเรียก base_price และ discount_percent

แผนผังการทำงาน (flow)
    main: size, member, coupon = รับค่า (yes/no แปลงเป็น True/False)
          total = final_price(size, is_member, has_coupon)
          total == 0 ? ── ใช่ → Unknown size    ไม่ใช่ → Price: ... baht

    final_price ──► price = base_price(size) ── 0 ? → return 0
                └─► percent = discount_percent(is_member, has_coupon)
                    return price - price * percent // 100

    discount_percent
        is_member and has_coupon ? ── ใช่ → 20      ← ต้องตรวจ and ก่อน or
        is_member or has_coupon ?  ── ใช่ → 10
        นอกนั้น                         → 0

ตัวอย่าง
    ป้อน L, yes, yes        ป้อน M, no, yes        ป้อน XL, yes, no
        Price: 52 baht          Price: 50 baht         Unknown size

ตรวจ:  python check.py r09
"""


def base_price(size):
    pass  # TODO


def discount_percent(is_member, has_coupon):
    pass  # TODO


def final_price(size, is_member, has_coupon):
    pass  # TODO


# ===== ส่วนหลัก =====
# TODO
