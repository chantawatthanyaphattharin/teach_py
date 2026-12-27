r"""
🔴 LAB 12 · เมนูธนาคาร (while True + break + if-elif)            (รวมทั้งบท + บท 02)

บัญชีเริ่มต้นมีเงิน 1000 บาท วนรับเมนูไปเรื่อย ๆ จนกว่าจะเลือก 0
    "1"  ฝาก   ถามจำนวนเงิน · มากกว่า 0 → บวกเข้า แล้วพิมพ์ Balance: ยอด · ไม่งั้น Invalid amount
    "2"  ถอน   ถามจำนวนเงิน · ไม่เกิน 0 → Invalid amount · มากกว่ายอด → Not enough money
                              · นอกนั้นหักออก แล้วพิมพ์ Balance: ยอด
    "3"  ดูยอด พิมพ์ Balance: ยอด
    "0"  พิมพ์ Goodbye แล้วจบโปรแกรม
    อื่น ๆ  พิมพ์ Invalid choice

    ป้อน 1, 500, 2, 200, 3, 0
        Balance: 1500
        Balance: 1300
        Balance: 1300
        Goodbye

กติกา: ใช้ while True + break · ถามจำนวนเงินเฉพาะเมนู 1 และ 2
       ไม่ต้องพิมพ์รายการเมนูเอง (อยู่ในข้อความของ input แล้ว)

ตรวจ:  python check.py 12
"""
balance = 1000

# TODO: while True:
#           choice = input("1=deposit 2=withdraw 3=balance 0=exit: ")
#           ...
