# เฉลย LAB 05 · / // % แปลงวินาที
seconds = int(input("Total seconds: "))
hours = seconds // 3600
minutes = seconds % 3600 // 60
secs = seconds % 60
print(seconds, "seconds =", hours, "h", minutes, "m", secs, "s")

ANSWERS = {
    "7 / 2": 3.5,
    "7 // 2": 3,
    "-7 // 2": -4,     # ปัดลงไปทางลบ
    "7 % 3": 1,
    "-7 % 3": 2,       # -7 = 3 * (-3) + 2
    "2 ** 10": 1024,
}
