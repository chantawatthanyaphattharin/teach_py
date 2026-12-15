"""
🟡 LAB 13e · ลำดับของอาร์กิวเมนต์สำคัญ (ชุดวันที่ 15 ธ.ค. 2026 ข้อ 4)   (PDF หน้า 40–59 · ทฤษฎี T8)

อาร์กิวเมนต์ตัวที่ 1 ไปเป็นพารามิเตอร์ตัวที่ 1 ตัวที่ 2 ไปเป็นตัวที่ 2 ... ตามตำแหน่ง
ส่งครบแต่สลับลำดับ Python ไม่ฟ้อง error แต่ได้ผลผิดเงียบ ๆ (อันตรายกว่าพัง)
ฟังก์ชัน 3 ตัวข้างล่างเขียนถูกแล้ว ห้ามแก้ def

ส่วน A · 🧑 ทายผลของการเรียกใน ANSWERS (พิมพ์ค่าเอง ระวัง 25 กับ 25.0 ต่างกัน)

ส่วน B · โปรแกรมด้านล่างรันได้แต่ผลผิด แก้ "ตรงที่เรียกใช้" ให้ถูกตามข้อมูลนี้
  share  ค่าอาหาร 1200 บาท หารกัน 5 คน
  big    3 ยกกำลัง 4
  intro  Nok เรียนคณะ Engineering

ตรวจ:  python check.py 13e
"""


def divide(total, people):
    return total / people


def power(base, exponent):
    return base ** exponent


def introduce(name, faculty):
    return name + " studies in " + faculty


ANSWERS = {
    "divide(100, 4)": None,
    "divide(4, 100)": None,
    "power(2, 5)": None,
    "power(5, 2)": None,
}

share = divide(5, 1200)                      # 😵 ได้ 0.004166... ?!
big = power(4, 3)                            # 😵 ได้ 64 ?!
intro = introduce("Engineering", "Nok")      # 😵 อ่านแล้วแปลก ๆ

print(share)
print(big)
print(intro)
