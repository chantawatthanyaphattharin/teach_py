r"""
🟡 LAB 07 · รหัสผ่าน 3 ครั้ง (break)                           (PDF หน้า 19–20)

รหัสผ่านที่ถูกคือ "python" ให้ลองได้ไม่เกิน 3 ครั้ง
    ถูก   → พิมพ์ Welcome! แล้วหยุดถามทันที
    ผิด   → พิมพ์ Wrong password. N tries left.   (N = จำนวนครั้งที่เหลือ)
    ผิดครบ 3 ครั้ง → พิมพ์ Account locked.

    ป้อน a, python                       ป้อน a, b, c
        Wrong password. 2 tries left.        Wrong password. 2 tries left.
        Welcome!                             Wrong password. 1 tries left.
                                             Wrong password. 0 tries left.
                                             Account locked.

คำใบ้: ใช้ตัวแปร logged_in = False จำไว้ว่าเข้าได้หรือยัง แล้วเช็กหลังลูปจบ

กติกา: ใช้ลูปและ break · ถูกแล้วห้ามถามต่อ

ตรวจ:  python check.py 7
"""
PASSWORD = "python"
logged_in = False

# TODO: วนลองไม่เกิน 3 ครั้ง

# TODO: หลังลูป ถ้ายังเข้าไม่ได้ ให้พิมพ์ Account locked.
