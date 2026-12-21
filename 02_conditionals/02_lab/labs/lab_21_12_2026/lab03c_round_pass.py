"""
🟢 LAB 03c · เลขลงท้ายด้วย 0 และผลสอบ (if-else สองทาง)      ชุดเพิ่มเติม 2 จาก LAB 03 · 21 ธ.ค. 2026

ส่วน A · รับจำนวนเต็ม 1 ตัว แล้วบอกว่าเป็นเลขลงท้ายด้วย 0 (เลขกลม ๆ) หรือไม่
ส่วน B · รับคะแนน (มีทศนิยมได้)  คะแนนตั้งแต่ 50 ขึ้นไป ผลคือ Pass  นอกนั้น Fail

    ป้อน 120, 50                       ป้อน 125, 49.5
        Round number.                      Not a round number.
        Result: Pass                       Result: Fail

กติกา: ใช้ if-else ทั้งสองส่วน

ตรวจ:  python check.py 3c
"""
num = int(input("Enter a number: "))

# TODO ส่วน A: พิมพ์ Round number. หรือ Not a round number.

score = float(input("Score: "))

# TODO ส่วน B: เขียน if-else แทนบรรทัด result = None ให้ result เป็นข้อความ Pass หรือ Fail
result = None

print("Result:", result)
