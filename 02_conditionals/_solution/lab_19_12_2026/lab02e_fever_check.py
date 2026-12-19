# เฉลย LAB 02e · วัดไข้ก่อนเข้าคลินิก
temp = float(input("Body temperature: "))
room = "General"

if temp >= 37.5:
    print("High temperature!")
    room = "Isolation"

print("Room:", room)
print("Please wait for your queue.")
