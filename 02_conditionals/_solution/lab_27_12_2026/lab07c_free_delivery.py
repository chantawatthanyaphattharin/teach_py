# เฉลย LAB 07c · ส่งฟรีไหม (or ⭐⭐)
food = int(input("Food price: "))
member = input("Member? (yes/no): ")

if food >= 500 or member == "yes":       # ผ่านข้อเดียวก็พอ จึงใช้ or
    delivery = 0
else:                                    # มาถึงตรงนี้แปลว่าไม่ผ่านทั้งสองข้อ
    delivery = 40

total = food + delivery

print("Delivery:", delivery, "baht")
print("Total:", total, "baht")
