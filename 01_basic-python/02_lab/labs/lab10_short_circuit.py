"""
🟡 LAB 10 · Short-circuit หารอย่างปลอดภัย                   (PDF หน้า 31–33)

ส่วน A · โค้ดนี้พังเมื่อ y = 0 (ZeroDivisionError) เพราะหารก่อนเช็ก
         สลับลำดับให้ Python เช็ก y ก่อน แล้วหยุดเองเมื่อรู้ผลแน่นอนแล้ว
    ป้อน 10, 2 → safe: True   safe_or: False
    ป้อน 10, 0 → safe: False  safe_or: True     (ต้องไม่พัง!)

ส่วน B · 🧑 ทายผล (จากสไลด์หน้า 33)
    def isEven(n): ...      # print ทุกครั้งที่ถูกเรียก
    def isPositive(n): ...  # print ทุกครั้งที่ถูกเรียก
    test1:  isEven(-4) and isPositive(-4)
    test2:  isEven(-3) and isPositive(-3)
    calls_test1 / calls_test2   = มีการเรียกฟังก์ชันกี่ครั้ง (ตัวเลข)
    result_test1 / result_test2 = ผลลัพธ์ True/False
    false_and_2_or_3            = ผลของ  False and 2 or 3   (หน้า 31)

ตรวจ:  python check.py 10
"""
x = float(input("x: "))
y = float(input("y: "))

safe = (x / y > 1) and (y != 0)          # 💥 แก้ลำดับ
safe_or = (x / y == 0) or (y == 0)       # 💥 แก้ลำดับ
print("safe:", safe)
print("safe_or:", safe_or)

ANSWERS = {
    "calls_test1": None,
    "calls_test2": None,
    "result_test1": None,
    "result_test2": None,
    "false_and_2_or_3": None,
}
