# เฉลย LAB 02l · ตั้งชื่อให้สื่อความหมาย (ชุดเพิ่มเติม 11: แลกเงินกลับบ้าน)
usd = float(input("USD left: "))               # x1: เงินดอลลาร์ที่เหลือ · ป้อน 245
baht_per_usd = float(input("baht per USD: "))  # x2: อัตราแลกเปลี่ยน · ป้อน 35.87
baht = usd * baht_per_usd                      # x3: ≈ 8788.15 บาท
after_fee = baht - 150                         # ≈ 8638.15 บาท
after_fee_rounded = round(after_fee)           # 8638

print("baht =", baht)
print("after fee =", after_fee)
print("after fee (rounded) =", after_fee_rounded)
