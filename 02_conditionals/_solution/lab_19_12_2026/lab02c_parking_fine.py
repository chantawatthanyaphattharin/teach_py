# เฉลย LAB 02c · จอดรถเกินเวลา
hours = float(input("Parking hours: "))
fine = 0

if hours > 2:
    print("Over time limit!")
    fine = 50

print("Fine:", fine, "baht")
print("Drive safely.")
