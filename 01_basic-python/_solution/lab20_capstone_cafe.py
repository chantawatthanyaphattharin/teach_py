# เฉลย LAB 20 · Capstone ใบเสร็จร้านกาแฟ
def line_total(price, qty=1):
    return price * qty


def apply_discount(amount, member_rate=0):
    return amount * (1 - member_rate / 100)


def add_vat(amount, vat=7):
    return amount * (1 + vat / 100)


def format_line(label, amount):
    return "{:<18}{:>12.2f}".format(label, amount)


def make_receipt(item, price, qty=1, member_rate=0, vat=7):
    subtotal = line_total(price, qty)
    after = apply_discount(subtotal, member_rate)
    total = add_vat(after, vat)
    lines = [
        "{:*^30}".format(" CAFE CMU "),
        format_line("{} x{}".format(item, qty), subtotal),
        format_line("Discount {}%".format(member_rate), subtotal - after),
        format_line("VAT {}%".format(vat), total - after),
        format_line("Total", total),
        "*" * 30,
    ]
    return "\n".join(lines)


item = input("Item: ")
price = float(input("Price: "))
qty = int(input("Qty: "))
member_rate = int(input("Member discount %: "))
print(make_receipt(item, price, qty, member_rate))
