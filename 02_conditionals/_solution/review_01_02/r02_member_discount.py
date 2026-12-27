# เฉลย R02 · ราคาหลังลดสมาชิก
def final_price(price):
    discount = 0
    if price >= 1000:           # ตั้งแต่ 1000 รวม 1000
        discount = 100
    return price - discount


# ===== ส่วนหลัก =====
price = int(input("Price: "))
pay = final_price(price)
print("Pay:", pay, "baht")
