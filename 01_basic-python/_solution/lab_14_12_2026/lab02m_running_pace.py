# เฉลย LAB 02m · ตั้งชื่อให้สื่อความหมาย (ชุดเพิ่มเติม 12: วิ่งมินิมาราธอน)
run_minutes = 68                               # a1: เวลาที่วิ่ง (ตัวตั้ง)
run_km = 10.5                                  # a2: ระยะทาง (ตัวหาร)
pace = run_minutes / run_km                    # a3: ≈ 6.4762 นาทีต่อกิโลเมตร
speed_kmh = run_km / (run_minutes / 60)        # ≈ 9.2647 กม./ชม. (68 นาที = 68/60 ชั่วโมง)
pace_rounded = round(pace, 2)                  # 6.48

print("pace =", pace)
print("speed (km/h) =", speed_kmh)
print("pace (2 decimals) =", pace_rounded)
