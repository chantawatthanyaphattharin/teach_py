# เฉลย LAB 04b · ค่าฝุ่น PM2.5
pm25 = int(input("PM2.5: "))

if pm25 > 75:
    print("Unhealthy")
elif pm25 > 37:            # มาถึงตรงนี้แปลว่าไม่เกิน 75 แน่นอน
    print("Moderate")
else:
    print("Good")

print("Check the air every day")
