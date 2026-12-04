# เฉลย LAB 10 · Short-circuit หารอย่างปลอดภัย
x = float(input("x: "))
y = float(input("y: "))

safe = (y != 0) and (x / y > 1)       # ถ้า y == 0 จะหยุดที่ตัวแรก ไม่หาร
safe_or = (y == 0) or (x / y == 0)    # ถ้า y == 0 ได้ True ทันที ไม่หาร
print("safe:", safe)
print("safe_or:", safe_or)

ANSWERS = {
    "calls_test1": 2,        # isEven(-4) เป็น True จึงต้องเรียก isPositive ต่อ
    "calls_test2": 1,        # isEven(-3) เป็น False จบเลย
    "result_test1": False,
    "result_test2": False,
    "false_and_2_or_3": 3,   # (False and 2) → False แล้ว False or 3 → 3
}
