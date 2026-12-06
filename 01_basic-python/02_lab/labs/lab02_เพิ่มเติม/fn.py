# คือการกำหนดข้อมูลให้ ตัวแปรที่ชื่อว่าdistance, hour
distance = 157
hour = 2.4

# คือการรับค่าทาง แป้นพิมพ์
# distance = int(input("enter Input distance :" ))
# print("distance_value",distance)
# hour = float(input("enter Input hour :" ))
# print("hour_value",hour)


# การสรา้ง FN
def speedRound(distance, hour):
     speed = distance / hour
     return speed

def minutesHour(hour):
    minutes = hour * 60
    return minutes

def speedDcimals(speed):
    speed_rounded = round(speed,2)
    return speed_rounded
    
# การเรียนใช้ FN
total_speed = speedRound(distance, hour)
total_minutes = minutesHour(hour)
total_speedRounded = speedDcimals(total_speed)

# แสดงผลผ่านหน้าจอ
print("total_speed :", total_speed)
print("total_minutes :", total_minutes)
print("total_speedRounded :", total_speedRounded)
