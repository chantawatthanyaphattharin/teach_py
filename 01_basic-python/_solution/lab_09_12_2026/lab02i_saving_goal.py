# เฉลย LAB 02i · ตั้งชื่อให้สื่อความหมาย (ชุดเพิ่มเติม 8: เก็บเงินซื้อโทรศัพท์)
goal = 15000                                   # v: ราคาโทรศัพท์ (ตัวตั้ง)
monthly_saving = 1750                          # w: เก็บได้ต่อเดือน (ตัวหาร)
months = goal / monthly_saving                 # y: ≈ 8.5714 เดือน
daily_saving = monthly_saving / 30             # ≈ 58.33 บาทต่อวัน
months_rounded = round(months)                 # 9 (round ไม่ใส่ตำแหน่ง → int)

print("months =", months)
print("daily saving =", daily_saving)
print("months (rounded) =", months_rounded)
