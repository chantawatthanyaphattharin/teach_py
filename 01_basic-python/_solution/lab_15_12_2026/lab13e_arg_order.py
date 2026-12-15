# เฉลย LAB 13e · ลำดับของอาร์กิวเมนต์สำคัญ
def divide(total, people):
    return total / people


def power(base, exponent):
    return base ** exponent


def introduce(name, faculty):
    return name + " studies in " + faculty


ANSWERS = {
    "divide(100, 4)": 25.0,     # total=100, people=4 · / ได้ float เสมอ
    "divide(4, 100)": 0.04,     # สลับแล้ว total=4, people=100
    "power(2, 5)": 32,          # 2 ** 5
    "power(5, 2)": 25,          # 5 ** 2 สลับแล้วผลเปลี่ยน
}

share = divide(1200, 5)                      # total ก่อน แล้วค่อย people → 240.0
big = power(3, 4)                            # base=3, exponent=4 → 81
intro = introduce("Nok", "Engineering")      # name ก่อน แล้วค่อย faculty

print(share)
print(big)
print(intro)
