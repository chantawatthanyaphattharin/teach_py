# เฉลย R08 · ผลการเรียน
def final_result(score, attendance, project_done):
    if score < 0 or score > 100:
        return "Invalid score"
    elif score >= 80 and attendance >= 80:
        return "Pass with honors"
    elif score >= 50 and (attendance >= 80 or project_done):   # วงเล็บ: ผ่านเรื่องเข้าเรียนหรือโปรเจกต์อย่างใดอย่างหนึ่ง
        return "Pass"
    else:
        return "Fail"


# ===== ส่วนหลัก =====
score = float(input("Score: "))
attendance = float(input("Attendance (%): "))
project_done = input("Project submitted? (yes/no): ") == "yes"
print("Result:", final_result(score, attendance, project_done))
