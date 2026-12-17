"""
🟢 LAB 03 · เลขคู่เลขคี่ และราคาตั๋ว (if-else สองทาง)           (PDF หน้า 16–21)

ส่วน A · รับจำนวนเต็ม 1 ตัว แล้วบอกว่าเป็นเลขคู่หรือเลขคี่
ส่วน B · รับอายุ  ต่ำกว่า 12 ปี ตั๋วราคา 50 บาท  นอกนั้น 100 บาท

ป้อน 4, 11                             ป้อน 7, 12
    Your number is even.                   Your number is odd.
    Ticket: 50 baht                        Ticket: 100 baht

กติกา: ใช้ if-else ทั้งสองส่วน

ตรวจ:  python check.py 3
"""
num = int(input("Enter a number: "))

# TODO ส่วน A: พิมพ์ Your number is even. หรือ Your number is odd.

age = int(input("Age: "))

# TODO ส่วน B: ตั้งค่า price ให้ถูกตามอายุ
price = None

print("Ticket:", price, "baht")
