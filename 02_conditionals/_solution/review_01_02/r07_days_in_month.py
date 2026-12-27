# เฉลย R07 · จำนวนวันในเดือน
def is_leap(year):
    if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
        return True
    else:
        return False


def days_in_month(month, year):
    if month < 1 or month > 12:                                # กันเดือนผิดก่อน
        return 0
    elif month == 2:
        if is_leap(year):                                      # ฟังก์ชันเรียกฟังก์ชัน
            return 29
        else:
            return 28
    elif month == 4 or month == 6 or month == 9 or month == 11:
        return 30
    else:
        return 31


# ===== ส่วนหลัก =====
month = int(input("Month: "))
year = int(input("Year: "))
days = days_in_month(month, year)
if days == 0:
    print("Invalid month")
else:
    print("Days:", days)
