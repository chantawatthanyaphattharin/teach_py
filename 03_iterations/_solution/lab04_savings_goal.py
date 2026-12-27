# เฉลย LAB 04 · ออมเงินจนถึงเป้า
goal = int(input("Goal (baht): "))
per_day = int(input("Save per day: "))

total = 0
day = 0

while total < goal:              # ยังไม่ถึงเป้า = ออมต่อ
    day = day + 1
    total = total + per_day      # ตัวแปรในเงื่อนไขเปลี่ยนทุกรอบ ลูปจึงจบได้
    print("Day " + str(day) + ":", total, "baht")

print("Reached", goal, "baht in", day, "days")
