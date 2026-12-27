# เฉลย R09 · ร้านกาแฟ
def base_price(size):
    if size == "S":
        return 45
    elif size == "M":
        return 55
    elif size == "L":
        return 65
    else:
        return 0                        # ขนาดที่ไม่รู้จัก


def discount_percent(is_member, has_coupon):
    if is_member and has_coupon:        # ตรวจ and ก่อน เพราะถ้าตรวจ or ก่อน คนที่มีทั้งคู่จะได้แค่ 10
        return 20
    elif is_member or has_coupon:
        return 10
    else:
        return 0


def final_price(size, is_member, has_coupon):
    price = base_price(size)
    if price == 0:
        return 0
    percent = discount_percent(is_member, has_coupon)
    return price - price * percent // 100


# ===== ส่วนหลัก =====
size = input("Size (S/M/L): ")
is_member = input("Member? (yes/no): ") == "yes"
has_coupon = input("Coupon? (yes/no): ") == "yes"
total = final_price(size, is_member, has_coupon)
if total == 0:
    print("Unknown size")
else:
    print("Price:", total, "baht")
