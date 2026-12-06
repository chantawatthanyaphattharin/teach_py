# เฉลย LAB 02b · ตั้งชื่อให้สื่อความหมาย (ชุดเพิ่มเติม 1: ขับรถไปเที่ยว)
distance = 157               # x: กิโลเมตร (ตัวตั้งของการหาร)
hours = 2.4                  # y: ชั่วโมง (ตัวหาร)
speed = distance / hours     # z: ความเร็ว = ระยะทาง ÷ เวลา
minutes = hours * 60         # 1 ชั่วโมง = 60 นาที
speed_rounded = round(speed, 2)

print("speed =", speed)
print("minutes =", minutes)
print("speed (2 decimals) =", speed_rounded)
