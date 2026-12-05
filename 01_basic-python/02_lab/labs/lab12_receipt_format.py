"""
🟡 LAB 12 · print + format ใบเสร็จ                          (PDF หน้า 48–55)

รับชื่อสินค้า ราคา จำนวน แล้วพิมพ์ใบเสร็จกว้าง 30 ตัวอักษร
ป้อน Latte, 65, 2 ต้องได้ (ทุกตัวอักษร ทุกช่องว่าง)

    ********** RECEIPT ***********      "{:*^30}"          กลาง เติม *
    Item            Qty      Price      "{:<14}{:>5}{:>11}"
    ------------------------------
    Latte             2      65.00      "{:<14}{:>5}{:>11.2f}"
    ------------------------------
    Total                   130.00      "{:<19}{:>11.2f}"
    ==============================
    Thank-you-for-coming                print 4 คำ ใช้ sep="-"
    Paid in full                        print 2 ครั้ง ครั้งแรกใช้ end=" "

ส่วน B · เปอร์เซ็นต์ (PDF หน้า 55) ไม่ต้อง print เก็บใส่ตัวแปรอย่างเดียว
    สอบได้ points = 19 จาก total = 22 คะแนน
    score_text ต้องได้  'Correct answers: 86.36%'
    ใช้ format แบบเปอร์เซ็นต์ คำนวณจาก points / total (ห้ามพิมพ์ 86.36 เอง)

ตรวจ:  python check.py 12
"""
item = input("Item: ")
price = float(input("Price: "))
qty = int(input("Qty: "))

print("{:*^30}".format(" RECEIPT "))
# TODO: บรรทัดที่เหลือ

# ส่วน B
points = 19
total = 22
score_text = None    # TODO
