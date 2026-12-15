# เฉลย LAB 02j · ตั้งชื่อให้สื่อความหมาย (ชุดเพิ่มเติม 9: ดาวน์โหลดเกม)
file_mb = float(input("file size (MB): "))     # n1: ขนาดไฟล์ (ตัวตั้ง) · ป้อน 1536
mb_per_sec = float(input("speed (MB/s): "))    # n2: ความเร็ว (ตัวหาร) · ป้อน 12.5
seconds = file_mb / mb_per_sec                 # n3: 122.88 วินาที
minutes = seconds / 60                         # ≈ 2.048 นาที
seconds_rounded = round(seconds)               # 123 (round ไม่ใส่ตำแหน่ง → int)

print("seconds =", seconds)
print("minutes =", minutes)
print("seconds (rounded) =", seconds_rounded)
