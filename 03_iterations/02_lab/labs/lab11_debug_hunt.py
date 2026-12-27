r"""
🔴 LAB 11 · ล่าบั๊กลูป 7 ตัว                                    (รวมทั้งบท)

ไฟล์นี้มีบั๊ก 7 ตัว (SyntaxError 1 ตัว + บั๊กตรรกะ 6 ตัว ตัวหนึ่งทำให้วนไม่จบ)
แก้เฉพาะจุดที่ผิด แล้วจดในกระดาษว่าแต่ละตัวผิดเพราะอะไร

ผลที่ถูก
    count_down_sum(3)         → 6       (3 + 2 + 1)
    sum_to(5)                 → 15      (1 + 2 + 3 + 4 + 5)
    factorial(5)              → 120     factorial(0) → 1
    first_multiple(10, 3)     → 12      เลขแรกที่ >= 10 และหาร 3 ลงตัว
    average_of_evens(10)      → 6.0     ค่าเฉลี่ยของ 2 4 6 8 10 · ไม่มีเลขคู่เลยคืน 0
    has_digit_seven(172)      → True    has_digit_seven(123) → False

💡 ถ้ารันแล้วค้าง กด Ctrl + C เพื่อหยุดโปรแกรม (ตัวตรวจหยุดให้เองภายในไม่กี่วินาที)

ตรวจ:  python check.py 11
"""


def count_down_sum(n):
    total = 0
    while n > 0
        total = total + n
    return total


def sum_to(n):
    total = 0
    for i in range(1, n):
        total = total + i
    return total


def factorial(n):
    result = 0
    for i in range(1, n + 1):
        result = result * i
    return result


def first_multiple(n, k):
    while n % k == 0:
        n = n + 1
    return n


def average_of_evens(limit):
    total = 0
    count = 0
    for i in range(1, limit + 1):
        if i % 2 == 0:
            total = total + i
        count = count + 1
    if count == 0:
        return 0
    return total / count


def has_digit_seven(n):
    while n > 0:
        if n % 10 == 7:
            return True
        else:
            return False
        n = n // 10
    return False
