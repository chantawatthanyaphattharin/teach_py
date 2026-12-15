# เฉลย LAB 13e · ส่งตัวแปรให้ตรงลำดับพารามิเตอร์
def divide(total, people):
    return total / people


def power(base, exponent):
    return base ** exponent


def introduce(name, faculty):
    return name + " studies in " + faculty


food_bill = 1200
friends = 5
number = 3
times = 4
student = "Nok"
major = "Engineering"

ANSWERS = {
    "divide(friends, food_bill) → total ได้ค่า": 5,       # ตัวแรกที่ส่งคือ friends
    "divide(friends, food_bill) → people ได้ค่า": 1200,
    "power(times, number) → base ได้ค่า": 4,
    "power(times, number) → exponent ได้ค่า": 3,
}

share = divide(food_bill, friends)          # total ← food_bill, people ← friends → 240.0
big = power(number, times)                  # base ← number, exponent ← times → 81
intro = introduce(student, major)           # name ← student, faculty ← major

print(share)
print(big)
print(intro)
