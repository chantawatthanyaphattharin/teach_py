# เฉลย LAB 09 · and / or / not ปีอธิกสุรทิน
year = int(input("Year: "))
is_leap = ((year % 4 == 0) and (year % 100 != 0)) or (year % 400 == 0)
print(year, "leap?", is_leap)
