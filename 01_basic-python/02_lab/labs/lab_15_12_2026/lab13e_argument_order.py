"""
🟡 LAB 13e · ส่งตัวแปรให้ตรงลำดับพารามิเตอร์ (ชุดวันที่ 15 ธ.ค. 2026 ข้อ 4)   (PDF หน้า 40–59 · ทฤษฎี T8)

Python จับคู่ "ตามตำแหน่ง" ไม่ได้ดูชื่อตัวแปร
    def divide(total, people): ...
    divide(friends, food_bill)   → total ได้ค่าใน friends, people ได้ค่าใน food_bill
ส่งครบแต่สลับลำดับ Python ไม่ฟ้อง error แต่ได้ผลผิดเงียบ ๆ (อันตรายกว่าพัง)

ฟังก์ชัน 3 ตัวและตัวแปรข้างล่างเขียนถูกแล้ว ห้ามแก้ def และห้ามแก้ตัวแปรที่ประกาศไว้

ส่วน A · 🧑 ตามโค้ดที่ยังผิดอยู่ พารามิเตอร์ได้ค่าอะไร ตอบใน ANSWERS (พิมพ์ค่าเอง)

ส่วน B · โปรแกรมรันได้แต่ผลผิด แก้ "ตรงที่เรียกฟังก์ชัน" ให้ส่งตัวแปรตรงลำดับพารามิเตอร์
  share  ค่าอาหาร food_bill หารกัน friends คน            → ควรได้ 240.0
  big    number ยกกำลัง times                            → ควรได้ 81
  intro  student เรียนคณะ major                          → ควรได้ "Nok studies in Engineering"

ตรวจ:  python check.py 13e
"""


def divide(total, people):
    return total / people


def power(base, exponent):
    return base ** exponent


def introduce(name, faculty):
    return name + " studies in " + faculty


food_bill = 1200
friends = 5
number = 3
times = 4
student = "Nok"
major = "Engineering"

ANSWERS = {
    "divide(friends, food_bill) → total ได้ค่า": None,
    "divide(friends, food_bill) → people ได้ค่า": None,
    "power(times, number) → base ได้ค่า": None,
    "power(times, number) → exponent ได้ค่า": None,
}

share = divide(friends, food_bill)          # 😵 ได้ 0.004166... ?!
big = power(times, number)                  # 😵 ได้ 64 ?!
intro = introduce(major, student)           # 😵 อ่านแล้วแปลก ๆ

print(share)
print(big)
print(intro)
