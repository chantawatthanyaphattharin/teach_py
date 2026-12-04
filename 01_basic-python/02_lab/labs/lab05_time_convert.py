"""
🟢 LAB 05 · / // % แปลงวินาที                              (PDF หน้า 23)

ส่วน A · รับจำนวนวินาที แล้วแปลงเป็น ชั่วโมง นาที วินาที
    ป้อน 9876  →  9876 seconds = 2 h 44 m 36 s
    ป้อน 3600  →  3600 seconds = 1 h 0 m 0 s
ต้องใช้ทั้ง // และ %

ส่วน B · 🧑 ทายผลของนิพจน์ใน ANSWERS (พิมพ์ตัวเลขเอง ระวัง 3 กับ 3.0 ต่างกัน)

ตรวจ:  python check.py 5
"""
seconds = int(input("Total seconds: "))

# TODO: คำนวณ hours, minutes, secs
hours = 0
minutes = 0
secs = 0

print(seconds, "seconds =", hours, "h", minutes, "m", secs, "s")

ANSWERS = {
    "7 / 2": None,
    "7 // 2": None,
    "-7 // 2": None,
    "7 % 3": None,
    "-7 % 3": None,
    "2 ** 10": None,
}
