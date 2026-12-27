r"""
🟢 LAB 04 · ออมเงินจนถึงเป้า (while)                          (PDF หน้า 13–16)

รับเป้าหมาย (goal) และเงินที่ออมได้ต่อวัน (per_day)
ออมไปทีละวัน พิมพ์ยอดสะสมของทุกวัน จนกว่ายอดจะถึงเป้า (เท่ากับหรือเกิน)

    ป้อน 200, 50                    ป้อน 210, 50
        Day 1: 50 baht                  Day 1: 50 baht
        Day 2: 100 baht                 ...
        Day 3: 150 baht                 Day 5: 250 baht
        Day 4: 200 baht                 Reached 210 baht in 5 days
        Reached 200 baht in 4 days

    ถ้าเป้าเป็น 0 ไม่ต้องออมเลย → Reached 0 baht in 0 days

กติกา: ใช้ while เพราะไม่รู้ล่วงหน้าว่าต้องออมกี่วัน

ตรวจ:  python check.py 4
"""
goal = int(input("Goal (baht): "))
per_day = int(input("Save per day: "))

total = 0
day = 0

# TODO: while ยอดยังไม่ถึงเป้า: เพิ่มวัน เพิ่มเงิน แล้วพิมพ์ Day ...

print("Reached", goal, "baht in", day, "days")
