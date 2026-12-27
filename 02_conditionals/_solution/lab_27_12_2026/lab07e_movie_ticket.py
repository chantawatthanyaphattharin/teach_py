# เฉลย LAB 07e · ตั๋วหนัง (⭐⭐⭐⭐)
age = int(input("Age: "))
student = input("Student? (yes/no): ")
day = input("Day (mon/tue/wed/thu/fri/sat/sun): ")

if age < 12 or age >= 60:                    # คน 1 คนเป็นเด็กกับผู้สูงอายุพร้อมกันไม่ได้ → or
    print("Ticket: 80 baht")
elif student == "yes" and day == "wed":      # ต้องเป็นนักเรียน และมาวันพุธด้วย → and
    print("Ticket: 100 baht")
elif day == "sat" or day == "sun":           # เขียน day == ให้ครบทั้งสองข้าง
    print("Ticket: 200 baht")
else:
    print("Ticket: 160 baht")

print("Enjoy the movie!")
