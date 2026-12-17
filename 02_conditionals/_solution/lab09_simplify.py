# เฉลย LAB 09 · ย่อเงื่อนไขให้สั้น
def is_even(n):
    return n % 2 == 0


def is_weekend(day):
    return day == "sat" or day == "sun"


def is_passed(score, attended):
    return score >= 50 and attended


def can_enter(age, banned):
    return age >= 18 and not banned


def outside_range(x):
    return x < 10 or x > 20
