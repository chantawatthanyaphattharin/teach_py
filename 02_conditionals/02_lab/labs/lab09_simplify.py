"""
🟡 LAB 09 · ย่อเงื่อนไขให้สั้น                                (PDF หน้า 2, 31–33)

ฟังก์ชันทั้ง 5 ทำงานถูกแล้ว แต่เขียนยาวเกินจำเป็น
ย่อแต่ละฟังก์ชันให้เหลือ return บรรทัดเดียว โดยผลต้องเหมือนเดิมทุกกรณี

กติกา
  - ห้ามใช้ if ในไฟล์นี้
  - ห้ามเทียบกับ True หรือ False ตรง ๆ (เช่น banned == True)
  - outside_range ห้ามใช้คำว่า not

หลักคิด: ผลของการเปรียบเทียบเป็น True/False อยู่แล้ว ส่งกลับไปได้เลย

ตรวจ:  python check.py 9
"""


def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False


def is_weekend(day):
    if day == "sat":
        return True
    elif day == "sun":
        return True
    else:
        return False


def is_passed(score, attended):
    if score >= 50:
        if attended == True:
            return True
        else:
            return False
    else:
        return False


def can_enter(age, banned):
    if banned == True:
        return False
    else:
        if age >= 18:
            return True
        else:
            return False


def outside_range(x):
    if not (x >= 10 and x <= 20):
        return True
    else:
        return False
