# เฉลย LAB 02g · ตั้งชื่อให้สื่อความหมาย (ชุดเพิ่มเติม 6: น้ำมันรถ)
trip_km = 420                                  # j: ระยะทาง (ตัวตั้ง)
fuel_liters = 28.5                             # k: น้ำมันที่ใช้ (ตัวหาร)
km_per_liter = trip_km / fuel_liters           # l: กิโลเมตรต่อลิตร ≈ 14.7368
fuel_cost = fuel_liters * 33.5                 # 954.75 บาท
km_per_liter_rounded = round(km_per_liter, 2)  # 14.74

print("km per liter =", km_per_liter)
print("fuel cost =", fuel_cost)
print("km per liter (2 decimals) =", km_per_liter_rounded)
