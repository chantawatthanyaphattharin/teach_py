r"""
🟡 LAB 08e · ถอนเงินตู้ ATM (if ซ้อน if ⭐⭐⭐⭐ ซ้อน 3 ชั้น)      ชุดเพิ่มเติม 4 จาก LAB 08 · 25 ธ.ค. 2026

เรื่องราว
    บัญชีมีเงิน 5000 บาท รหัสที่ถูกคือ "2580"
    ตู้จะปล่อยเงินได้ต้องผ่าน 3 ด่านตามลำดับ

    ด่าน 1  รหัสถูกไหม                      ผิด → Wrong PIN.  (ไม่ต้องถามจำนวนเงิน)
    ด่าน 2  จำนวนเงินมากกว่า 0 และหาร 100 ลงตัวไหม
                                            ไม่ผ่าน → Amount must be more than 0 and a multiple of 100.
    ด่าน 3  เงินในบัญชีพอไหม (ถอนได้ถึงเท่ากับเงินที่มี)
                                            ไม่พอ → Not enough money.
    ผ่านครบ → หักเงินออกจาก balance แล้วพิมพ์ 2 บรรทัด
                  Please take your cash: 1500 baht
                  Balance: 3500 baht

ของใหม่ในข้อนี้
    ซ้อนลึก 3 ชั้น แต่ละชั้นมี else ของตัวเอง
    อ่านให้ออกว่า else ไหนเป็นคู่ของ if ไหน ดูจากการเยื้อง: else อยู่ตรงคอลัมน์เดียวกับ if คู่ของมัน

    if รหัสถูก:
        if เงินถูกรูปแบบ:
            if เงินพอ:
                จ่ายเงิน
            else:               ← คู่ของ "เงินพอ"
                Not enough money.
        else:                   ← คู่ของ "เงินถูกรูปแบบ"
            Amount must be ...
    else:                       ← คู่ของ "รหัสถูก"
        Wrong PIN.

ตัวอย่าง
    ป้อน 2580, 1500                       ป้อน 2580, 250                                 ป้อน 1111
        Please take your cash: 1500 baht      Amount must be more than 0 and ...             Wrong PIN.
        Balance: 3500 baht                    Thank you for using our ATM.                  Thank you for using our ATM.
        Thank you for using our ATM.

กติกา
    - รหัสเทียบเป็นข้อความ ห้ามแก้บรรทัด pin = input(...)
    - ถามจำนวนเงินเฉพาะตอนรหัสถูก
    - ใช้ if ซ้อนกัน 3 ชั้น
    - บรรทัด Thank you ... ต้องพิมพ์ทุกครั้ง

ตรวจ:  python check.py 8e
"""
balance = 5000
pin = input("PIN: ")

# TODO: ด่าน 1 รหัสถูกไหม
#       ข้างในรับ amount = int(input("Amount: "))
#       ด่าน 2 และด่าน 3 ซ้อนเข้าไปทีละชั้น

print("Thank you for using our ATM.")
