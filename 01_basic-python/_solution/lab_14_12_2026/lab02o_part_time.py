# เฉลย LAB 02o · ตั้งชื่อให้สื่อความหมาย (ชุดเพิ่มเติม 14: งาน part-time)
earned = 3420                                  # t1: เงินที่ได้ (ตัวตั้ง)
work_hours = 36.5                              # t2: ชั่วโมงทำงาน (ตัวหาร)
wage_per_hour = earned / work_hours            # t3: ≈ 93.6986 บาทต่อชั่วโมง
daily_wage = wage_per_hour * 8                 # ≈ 749.589 บาทต่อวัน
wage_rounded = round(wage_per_hour, 2)         # 93.7 (ไม่ใช่ 93.70 เพราะ float ไม่เก็บ 0 ท้าย)

print("wage per hour =", wage_per_hour)
print("daily wage =", daily_wage)
print("wage (2 decimals) =", wage_rounded)
