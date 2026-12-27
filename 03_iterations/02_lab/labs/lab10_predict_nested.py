r"""
🟡 LAB 10 · ลูปซ้อน ทายผล                                     (PDF หน้า 29, 32, 39, 41–43)

🧑 n1 และ n2 ถามว่าพิมพ์ "กี่บรรทัด" ตอบเป็นตัวเลข เช่น 4
   n3–n6 ถามว่าพิมพ์อะไร ตอบเป็นข้อความ (หลายบรรทัดคั่นด้วยช่องว่างหรือ \n ก็ได้)

# n1 (Exercise 3)            # n2                         # n5 (บั๊กชื่อตัวแปรซ้ำ หน้า 32)
for i in range(4):           for i in range(2, 5):        for i in range(3):
    for j in range(i):           for j in range(3):           for i in range(2):
        print("hi")                  print("*")                   pass
                                                              print(i)
# n3                         # n4                         # n6
for i in range(3):           for i in range(3):           total = 0
    for j in range(3):           for j in range(3):       for i in range(1, 4):
        if j == i:                   if j == i:               for j in range(1, 4):
            break                        continue                 total = total + i * j
        print(i, j)                  print(i, j)          print(total)

กติกา: พิมพ์คำตอบเอง ห้ามเขียนโค้ดคำนวณ

ตรวจ:  python check.py 10
"""
ANSWERS = {
    "n1": None,
    "n2": None,
    "n3": None,
    "n4": None,
    "n5": None,
    "n6": None,
}
