# เฉลย LAB 02c · ตั้งชื่อให้สื่อความหมาย (ชุดเพิ่มเติม 2: ลดราคาเสื้อ)
price = 1249                                   # m: ราคาเต็ม
discount_rate = 0.13                           # n: ส่วนลด 13%
final_price = price - price * discount_rate    # k: ราคาหลังลด
saving = price - final_price                   # หรือ price * discount_rate
final_rounded = round(final_price)             # round ไม่ใส่ตำแหน่ง → ได้ int

print("final price =", final_price)
print("saving =", saving)                      # 162.3699999999999 ← float เก็บทศนิยมไม่ตรงเป๊ะ
print("final (rounded) =", final_rounded)
