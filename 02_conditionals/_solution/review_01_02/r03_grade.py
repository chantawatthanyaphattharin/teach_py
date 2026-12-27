# เฉลย R03 · ตัดเกรด
def grade(score):
    if score >= 80:
        return "A"
    elif score >= 70:          # มาถึงตรงนี้แปลว่าไม่ถึง 80 แน่นอน
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"


# ===== ส่วนหลัก =====
score = float(input("Score: "))
print("Grade:", grade(score))      # เรียกฟังก์ชันข้างใน print ได้เลย
