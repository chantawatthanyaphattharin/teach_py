# เฉลย R01 · เลขคู่หรือเลขคี่
def even_or_odd(n):
    if n % 2 == 0:          # หาร 2 ลงตัว
        return "even"
    else:
        return "odd"


# ===== ส่วนหลัก =====
num = int(input("Number: "))        # 1. รับค่าเก็บในตัวแปร
result = even_or_odd(num)           # 2. ส่ง num เข้าฟังก์ชัน (n ในฟังก์ชันได้ค่าเดียวกับ num)
print(num, "is", result)            # 4. ใช้ค่าที่ฟังก์ชันส่งกลับ
