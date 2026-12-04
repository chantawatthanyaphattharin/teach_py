"""
🟡 LAB 08 · Boolean และกับดัก float                         (PDF หน้า 26–30, ข้อ 4)

ส่วน A · ถ้า x = 5 นิพจน์ต่อไปนี้ได้ True หรือ False (พิมพ์ True/False เอง)
    a.  (x < 6 and not (x > 4))
    b.  (not (-x < 0 or x > 10))
    c.  (x != 5 and x < 6)
    d.  (not (x == 5) or x <= 5)
    แล้วตอบ odd_one ว่าข้อไหน (a/b/c/d) ให้ผลต่างจากข้ออื่น

ส่วน B · 0.1 + 0.1 + 0.1 เท่ากับ 0.3 ไหม?
    d1 = 0.1 + 0.1 + 0.1   d2 = 0.3
    same    = ผลของ d1 == d2
    epsilon = 10 ** -10
    close   = ผลต่างแบบไม่คิดเครื่องหมาย (abs) ของ d2 - d1 น้อยกว่า epsilon ไหม

ตรวจ:  python check.py 8
"""
ANSWERS = {
    "a": None,
    "b": None,
    "c": None,
    "d": None,
    "odd_one": None,
}

d1 = 0.1 + 0.1 + 0.1
d2 = 0.3
same = None      # TODO
epsilon = None   # TODO
close = None     # TODO
print(d1, same, close)
