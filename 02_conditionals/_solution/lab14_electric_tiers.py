# เฉลย LAB 14 · ค่าไฟขั้นบันได
def electric_bill(units):
    if units < 0:
        return "invalid"
    elif units <= 50:
        return units * 3
    elif units <= 150:
        return 50 * 3 + (units - 50) * 4
    else:
        return 50 * 3 + 100 * 4 + (units - 150) * 5


def final_bill(units, is_member):
    bill = electric_bill(units)
    if bill == "invalid":            # ต้องตรวจก่อน เพราะ "invalid" > 500 จะพัง
        return "invalid"
    elif bill > 500:
        if is_member:
            return bill * 0.90
        else:
            return bill * 0.95
    else:
        return bill
