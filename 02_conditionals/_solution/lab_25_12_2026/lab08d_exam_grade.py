# เฉลย LAB 08d · สิทธิ์สอบและเกรด (if ซ้อน if ⭐⭐⭐)
attendance = float(input("Attendance (%): "))

if attendance >= 80:                       # ชั้น 1: มีสิทธิ์สอบไหม
    score = float(input("Score: "))
    if score >= 80:                        # ชั้น 2: ตัดเกรด เรียงจากสูงไปต่ำ
        print("Grade: A")
    elif score >= 70:
        print("Grade: B")
    elif score >= 60:
        print("Grade: C")
    elif score >= 50:
        print("Grade: D")
    else:
        print("Grade: F")
else:
    print("Not allowed to take the exam.")

print("End of report.")
