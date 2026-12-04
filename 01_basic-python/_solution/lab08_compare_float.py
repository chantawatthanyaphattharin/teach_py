# เฉลย LAB 08 · Boolean และกับดัก float
ANSWERS = {
    "a": False,   # 5 < 6 and not (5 > 4) → True and False
    "b": False,   # not (-5 < 0 or 5 > 10) → not True
    "c": False,   # 5 != 5 → False
    "d": True,    # not (5 == 5) or 5 <= 5 → False or True
    "odd_one": "d",
}

d1 = 0.1 + 0.1 + 0.1
d2 = 0.3
same = d1 == d2
epsilon = 10 ** -10
close = abs(d2 - d1) < epsilon
print(d1, same, close)
