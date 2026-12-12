# เฉลย LAB 02j · ตั้งชื่อให้สื่อความหมาย (ชุดเพิ่มเติม 9: ดาวน์โหลดเกม)
file_mb = 1536                                 # n1: ขนาดไฟล์ (ตัวตั้ง)
mb_per_sec = 12.5                              # n2: ความเร็ว (ตัวหาร)
seconds = file_mb / mb_per_sec                 # n3: 122.88 วินาที
minutes = seconds / 60                         # ≈ 2.048 นาที
seconds_rounded = round(seconds)               # 123 (round ไม่ใส่ตำแหน่ง → int)

print("seconds =", seconds)
print("minutes =", minutes)
print("seconds (rounded) =", seconds_rounded)
