# เฉลย R05 · ตั๋วสวนสนุก 2 คน
def ticket_price(age):
    if age < 3 or age >= 65:       # ฟรีถ้าผ่านข้อใดข้อหนึ่ง
        return 0
    elif age < 12:                 # ตรวจหลังข้อฟรี เด็ก 2 ขวบจึงได้ฟรี ไม่ใช่ 100
        return 100
    else:
        return 200


# ===== ส่วนหลัก =====
age1 = int(input("Age of person 1: "))
age2 = int(input("Age of person 2: "))
p1 = ticket_price(age1)            # เขียนเงื่อนไขครั้งเดียว ใช้ได้กับทุกคน
p2 = ticket_price(age2)
print("Person 1:", p1, "baht")
print("Person 2:", p2, "baht")
print("Total:", p1 + p2, "baht")
