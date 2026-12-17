"""
🔴 LAB 11 · ไล่โค้ดทีละบรรทัด แนวข้อสอบ                        (PDF หน้า 35–40)

🧑 q1–q6 ทายว่าพิมพ์ตัวอักษรอะไรบ้าง ตอบติดกันตามลำดับ เช่น "XY"

# q1                                 # q2                  # q3
x = False                            x = 15                x = 7
y = True                             if x > 10:            if x > 10:
z = False                                print("A")            print("A")
if x and y or z:                     if x > 20:            elif x > 5:
    print("A")                           print("B")            print("B")
elif not x and z:                    else:                 elif x > 6:
    print("B")                           print("C")            print("C")
elif not (x or z) and y:             print("D")            else:
    print("C")                                                 print("D")
else:
    print("D")

# q4                     # q5                     # q6
a = 5                    a = 5                    false = 3 < 1
b = 0                    b = 0                    x = 2
if a > 3:                if a > 3:                if false:
    if b > 3:                if b > 3:                print("A")
        print("A")               print("A")       if x == 1 or 5:
else:                        else:                    print("B")
    print("B")                   print("B")       else:
print("C")               print("C")                   print("C")

q7–q8 ดูโค้ดนี้ ถ้า speed เป็นจำนวนเต็ม
    if speed < 40:
        print("slow")
    elif speed < 80:
        print("normal")
    elif speed < 120:
        print("fast")
    else:
        print("danger")
  q7 = speed ที่ "น้อยที่สุด" ที่พิมพ์ fast      q8 = speed ที่ "มากที่สุด" ที่พิมพ์ fast
  (ตอบเป็นตัวเลข)

ตรวจ:  python check.py 11
"""
ANSWERS = {
    "q1": None,
    "q2": None,
    "q3": None,
    "q4": None,
    "q5": None,
    "q6": None,
    "q7": None,
    "q8": None,
}
