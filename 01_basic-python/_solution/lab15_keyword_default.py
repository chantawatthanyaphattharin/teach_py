# เฉลย LAB 15 · Keyword argument + ค่าเริ่มต้น
def total_price(price, qty=1, vat=7, discount=0):
    amount = price * qty * (1 - discount / 100)
    return round(amount * (1 + vat / 100), 2)


ANSWERS = {
    "parrot(1000)": "ok",
    "parrot(voltage=1000)": "ok",
    "parrot(voltage=1000000, action='VOOOOOM')": "ok",
    "parrot(action='VOOOOOM', voltage=1000000)": "ok",     # keyword สลับลำดับได้
    "parrot('a million', 'bereft of life', 'jump')": "ok",
    "parrot()": "error",                                   # ขาด voltage
    "parrot(voltage=5.0, 'dead')": "error",                # positional ตามหลัง keyword
    "parrot(110, voltage=220)": "error",                   # ส่ง voltage ซ้ำ 2 ครั้ง
    "parrot(actor='John Cleese')": "error",                # ไม่มีพารามิเตอร์ชื่อ actor
}
