# เฉลย LAB 02l · ตั้งชื่อให้สื่อความหมาย (ชุดเพิ่มเติม 11: แลกเงินกลับบ้าน)
usd = 245                                      # x1: เงินดอลลาร์ที่เหลือ
baht_per_usd = 35.87                           # x2: อัตราแลกเปลี่ยน บาทต่อดอลลาร์
baht = usd * baht_per_usd                      # x3: ≈ 8788.15 บาท
after_fee = baht - 150                         # ≈ 8638.15 บาท
after_fee_rounded = round(after_fee)           # 8638

print("baht =", baht)
print("after fee =", after_fee)
print("after fee (rounded) =", after_fee_rounded)
