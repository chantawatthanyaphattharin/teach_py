r"""
🟢 LAB 05 · break / continue ทายผล                           (PDF หน้า 19–22)

🧑 ทายว่าแต่ละโปรแกรมพิมพ์อะไร ตอบเป็นข้อความ คั่นตัวเลขด้วยช่องว่าง เช่น "0 1 2"

# b1                       # b2                       # b3
for i in range(5):         for i in range(5):         for i in range(5):
    if i == 3:                 if i == 3:                 print(i)
        break                      continue               continue
    print(i)                   print(i)                   print(i ** 2)

# b4                       # b5                       # b6
n = 0                      for i in range(1, 10):     total = 0
while True:                    if i % 2 == 0:         for i in range(10):
    n = n + 2                      continue               if i % 3 == 0:
    if n > 7:                  if i > 6:                      continue
        break                      break                  total = total + i
print(n)                       print(i)               print(total)

กติกา: พิมพ์คำตอบเอง ห้ามเขียนโค้ดคำนวณ

ตรวจ:  python check.py 5
"""
ANSWERS = {
    "b1": None,
    "b2": None,
    "b3": None,
    "b4": None,
    "b5": None,
    "b6": None,
}
