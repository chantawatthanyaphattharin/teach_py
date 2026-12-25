# เฉลย LAB 08f · ค่าจอดรถห้าง (if ซ้อน if ⭐⭐⭐⭐⭐)
def parking_fee(hours, spent, is_member):
    if hours < 1:                          # กติกา 1: กันข้อมูลผิดก่อน
        return "invalid"

    if is_member:                          # กติกา 2: สมาชิก
        if hours <= 3:
            fee = 0
        else:
            fee = (hours - 3) * 10         # คิดเฉพาะชั่วโมงที่เกิน 3
    else:                                  # กติกา 3: ไม่ใช่สมาชิก
        if spent >= 500:
            if hours <= 2:
                fee = 0
            else:
                fee = (hours - 2) * 20     # คิดเฉพาะชั่วโมงที่เกิน 2
        else:
            fee = hours * 20               # คิดทุกชั่วโมง

    if fee > 200:                          # กติกา 4: เพดาน (ทำหลังรู้ค่า fee แล้วทุกกรณี)
        fee = 200
    return fee


print("Member 5 h:", parking_fee(5, 0, True))
print("Shopper 4 h:", parking_fee(4, 800, False))
print("Visitor 15 h:", parking_fee(15, 0, False))
