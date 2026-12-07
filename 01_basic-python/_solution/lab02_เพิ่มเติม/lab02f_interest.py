# เฉลย LAB 02f · ตั้งชื่อให้สื่อความหมาย (ชุดเพิ่มเติม 5: ดอกเบี้ยเงินฝาก)
deposit = 25000                        # g: เงินฝาก
interest_rate = 0.0185                 # h: ดอกเบี้ย 1.85% ต่อปี
interest = deposit * interest_rate     # i: ดอกเบี้ยที่ได้ใน 1 ปี
total = deposit + interest             # เงินรวมเมื่อครบ 1 ปี
interest_rounded = round(interest)     # 462 ไม่ใช่ 463!

print("interest =", interest)          # 462.5
print("total =", total)
print("interest (rounded) =", interest_rounded)   # .5 พอดี Python ปัดไปหาเลขคู่
