# เฉลย R10 · ตู้ตั๋วรถไฟฟ้า
def base_fare(stations):
    if stations < 1:
        return 0
    elif stations <= 3:
        return 16
    elif stations <= 6:
        return 23
    elif stations <= 10:
        return 30
    else:
        return 42


def discount_rate(age, is_student):
    if age < 14 or age >= 60:
        return 50
    elif is_student and age <= 23:
        return 20
    else:
        return 0


def final_fare(stations, age, is_student):
    fare = base_fare(stations)
    if fare == 0:
        return 0
    rate = discount_rate(age, is_student)
    return fare - fare * rate // 100


# ===== ส่วนหลัก =====
stations = int(input("Stations: "))
age = int(input("Age: "))
is_student = input("Student? (yes/no): ") == "yes"
fare = final_fare(stations, age, is_student)
if fare == 0:
    print("Invalid number of stations")
else:
    print("Base fare:", base_fare(stations), "baht")
    print("Discount:", str(discount_rate(age, is_student)) + "%")
    print("Pay:", fare, "baht")
