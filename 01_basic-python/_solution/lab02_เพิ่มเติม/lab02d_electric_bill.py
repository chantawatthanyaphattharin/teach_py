# เฉลย LAB 02d · ตั้งชื่อให้สื่อความหมาย (ชุดเพิ่มเติม 3: ค่าไฟฟ้า)
units = 245                            # p: จำนวนหน่วยที่ใช้
rate_per_unit = 4.18                   # q: ราคาต่อหน่วย (บาท)
bill = units * rate_per_unit           # r: ค่าไฟทั้งเดือน
daily_bill = bill / 30                 # ค่าไฟเฉลี่ยต่อวัน
daily_rounded = round(daily_bill, 2)   # 34.14

print("bill =", bill)
print("daily bill =", daily_bill)
print("daily (rounded) =", daily_rounded)
