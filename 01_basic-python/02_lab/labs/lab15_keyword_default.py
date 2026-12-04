"""
🔴 LAB 15 · Keyword argument + ค่าเริ่มต้น                   (PDF หน้า 60–63)

ส่วน A · เขียน total_price(price, qty=1, vat=7, discount=0)
    ราคารวม = price * qty → ลด discount % → บวก VAT vat %
    ปัดทศนิยม 2 ตำแหน่งด้วย round(..., 2)
        total_price(100)                      → 107.0
        total_price(100, 3)                   → 321.0
        total_price(100, discount=10)         → 96.3
        total_price(price=50, qty=2, vat=0)   → 100.0

ส่วน B · 🧑 ฟังก์ชันจากสไลด์หน้า 63
    def parrot(voltage, state='a stiff', action='voom', type='Norwegian Blue'):
    แต่ละการเรียกต่อไปนี้ "ok" หรือ "error"

ตรวจ:  python check.py 15
"""


def total_price(price):     # TODO: เพิ่มพารามิเตอร์ที่มีค่าเริ่มต้น
    pass


ANSWERS = {
    "parrot(1000)": None,
    "parrot(voltage=1000)": None,
    "parrot(voltage=1000000, action='VOOOOOM')": None,
    "parrot(action='VOOOOOM', voltage=1000000)": None,
    "parrot('a million', 'bereft of life', 'jump')": None,
    "parrot()": None,
    "parrot(voltage=5.0, 'dead')": None,
    "parrot(110, voltage=220)": None,
    "parrot(actor='John Cleese')": None,
}
