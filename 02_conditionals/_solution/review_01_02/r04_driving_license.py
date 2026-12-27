# เฉลย R04 · สมัครสอบใบขับขี่
def can_apply(age, trained):
    if age >= 18 and trained:          # trained เป็น True/False อยู่แล้ว ไม่ต้องเขียน == True
        return "Can apply"
    else:
        return "Cannot apply"


# ===== ส่วนหลัก =====
age = int(input("Age: "))
answer = input("Passed training? (yes/no): ")
trained = answer == "yes"              # ผลการเปรียบเทียบเป็น True หรือ False
print(can_apply(age, trained))
