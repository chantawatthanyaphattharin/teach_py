"""
🟢 LAB 03b · หาร 5 ลงตัว และตั๋วสวนสัตว์ (if-else สองทาง)      ชุดเพิ่มเติม 1 จาก LAB 03 · 21 ธ.ค. 2026

ส่วน A · รับจำนวนเต็ม 1 ตัว แล้วบอกว่าหารด้วย 5 ลงตัวหรือไม่
ส่วน B · รับอายุ  อายุตั้งแต่ 60 ปีขึ้นไป ตั๋วราคา 30 บาท  นอกนั้น 80 บาท

    ป้อน 25, 60                        ป้อน 12, 59
        Divisible by 5.                    Not divisible by 5.
        Zoo ticket: 30 baht                Zoo ticket: 80 baht

กติกา: ใช้ if-else ทั้งสองส่วน

ตรวจ:  python check.py 3b
"""
num = int(input("Enter a number: "))

# TODO ส่วน A: พิมพ์ Divisible by 5. หรือ Not divisible by 5.

age = int(input("Age: "))

# TODO ส่วน B: เขียน if-else แทนบรรทัด fee = None ให้ fee ถูกตามอายุ
fee = None

print("Zoo ticket:", fee, "baht")
