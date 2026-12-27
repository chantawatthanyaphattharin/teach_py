r"""
🟡 LAB 06 · รับตัวเลขจนพิมพ์ done                              (PDF หน้า 24–25 Exercise 2)

รับตัวเลขซ้ำไปเรื่อย ๆ จนกว่าผู้ใช้พิมพ์ done แล้วพิมพ์ ผลรวม จำนวน ค่าเฉลี่ย ในบรรทัดเดียว
ถ้าพิมพ์อย่างอื่นที่ไม่ใช่ตัวเลข ให้พิมพ์ Invalid input แล้วรับตัวต่อไป (ไม่นับตัวนั้น)
รับเฉพาะจำนวนเต็มตั้งแต่ 0 ขึ้นไป ใช้ ข้อความ.isdigit() เช็ก ("12".isdigit() ได้ True · "-3" และ "abc" ได้ False)

    Enter a number: 4
    Enter a number: 5
    Enter a number: bad data
    Invalid input
    Enter a number: 7
    Enter a number: done
    16 3 5.333333333333333

    ถ้าพิมพ์ done ตั้งแต่ตัวแรก (ไม่มีตัวเลขเลย) → No numbers entered   (ห้ามหารด้วย 0)

กติกา: ใช้ while True คู่กับ break

ตรวจ:  python check.py 6
"""
total = 0
count = 0

# TODO: while True:
#           รับข้อความ text = input("Enter a number: ")
#           ถ้าเป็น done → break
#           ถ้าเป็นตัวเลข → สะสม total และ count
#           ไม่งั้น → พิมพ์ Invalid input

# TODO: พิมพ์ผล (ระวังกรณีไม่มีตัวเลขเลย)
