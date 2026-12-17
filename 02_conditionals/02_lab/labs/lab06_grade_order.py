"""
🟡 LAB 06 · ตัดเกรด ลำดับเงื่อนไขสำคัญ                        (PDF หน้า 23–24, 37)

นักศึกษาได้ 95 คะแนน แต่ฟังก์ชัน grade ข้างล่างให้เกรดผิด 😵

ส่วน A · 🧑 อ่านโค้ด "ก่อนแก้" แล้วทายว่า grade(95) และ grade(40) คืนค่าอะไร
ส่วน B · ✍️ แก้ grade ให้ถูก
             80 ขึ้นไป → "A"    70 ขึ้นไป → "B"    60 ขึ้นไป → "C"
             50 ขึ้นไป → "D"    ต่ำกว่า 50 → "F"
         และถ้าคะแนนต่ำกว่า 0 หรือเกิน 100 ให้คืน "invalid"

กติกา: ฟังก์ชันต้อง return ไม่ใช่ print

ตรวจ:  python check.py 6
"""
ANSWERS = {
    "grade_95_before": None,
    "grade_40_before": None,
}


def grade(score):
    if score >= 50:
        return "D"
    elif score >= 60:
        return "C"
    elif score >= 70:
        return "B"
    elif score >= 80:
        return "A"
    else:
        return "F"
