# เฉลย LAB 07g · ทุนการศึกษา (⭐⭐⭐⭐⭐⭐)
def can_apply(gpa, income, is_athlete, has_penalty):
    good_student = gpa >= 3.5 and income <= 30000        # แบบเรียนดี ต้องครบทั้งสองข้อ
    good_athlete = is_athlete and gpa >= 2.5             # แบบนักกีฬา ต้องครบทั้งสองข้อ
    return (good_student or good_athlete) and not has_penalty


def scholarship(gpa, income, is_athlete, has_penalty):
    if gpa < 0 or gpa > 4:                               # นอกช่วง 0–4 → or
        return "invalid"
    elif not can_apply(gpa, income, is_athlete, has_penalty):
        return 0
    elif gpa >= 3.75 or income <= 10000:                 # มาถึงตรงนี้แปลว่าสมัครได้แน่ ๆ แล้ว
        return 20000
    else:
        return 10000


print("Good student:", scholarship(3.8, 25000, False, False))
print("Athlete:", scholarship(2.8, 90000, True, False))
print("Rich student:", scholarship(3.9, 50000, False, False))
