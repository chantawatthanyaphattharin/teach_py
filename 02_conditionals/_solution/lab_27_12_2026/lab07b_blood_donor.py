# เฉลย LAB 07b · บริจาคเลือด (and ⭐)
age = int(input("Age: "))
weight = float(input("Weight (kg): "))

if age >= 17 and weight >= 45:           # ต้องผ่านทั้งสองข้อ จึงใช้ and · "ตั้งแต่" ใช้ >=
    print("You can donate.")
else:                                    # ตกข้อเดียวหรือตกทั้งสองข้อก็มาทางนี้
    print("Not today.")

print("Thank you.")                      # ไม่เยื้อง = ทำทุกครั้ง
