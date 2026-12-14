# เฉลย LAB 02n · ตั้งชื่อให้สื่อความหมาย (ชุดเพิ่มเติม 13: ภาษีมูลค่าเพิ่ม)
price_before_vat = 879                         # c1: ราคาก่อน VAT
vat_rate = 0.07                                # c2: VAT 7%
vat = price_before_vat * vat_rate              # c3: ≈ 61.53
total_price = price_before_vat + vat           # ≈ 940.53
total_rounded = round(total_price)             # 941 (int)

print("vat =", vat)                            # 61.53000000000001 ← float เก็บทศนิยมไม่ตรงเป๊ะ
print("total price =", total_price)
print("total (rounded) =", total_rounded)
