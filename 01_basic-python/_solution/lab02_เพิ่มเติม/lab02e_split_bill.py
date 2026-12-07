# เฉลย LAB 02e · ตั้งชื่อให้สื่อความหมาย (ชุดเพิ่มเติม 4: หารค่าอาหาร)
total_bill = 1847                              # s: ค่าอาหารรวม (ตัวตั้ง)
people = 6                                     # t: จำนวนคน (ตัวหาร)
per_person = total_bill / people               # u: จ่ายคนละ
service_charge = total_bill * 0.1              # ค่าบริการ 10%
per_person_rounded = round(per_person, 2)      # 307.83

print("per person =", per_person)
print("service charge =", service_charge)      # 184.70000000000002 ← float เก็บทศนิยมไม่ตรงเป๊ะ
print("per person (rounded) =", per_person_rounded)
