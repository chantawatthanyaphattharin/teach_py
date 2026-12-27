# เฉลย LAB 11 · ล่าบั๊กลูป 7 ตัว
def count_down_sum(n):
    total = 0
    while n > 0:                     # บั๊ก 0: ลืม :
        total = total + n
        n = n - 1                    # บั๊ก 1: ไม่ลด n → วนไม่จบ
    return total


def sum_to(n):
    total = 0
    for i in range(1, n + 1):        # บั๊ก 2: range ไม่รวมตัวท้าย ต้อง n + 1
        total = total + i
    return total


def factorial(n):
    result = 1                       # บั๊ก 3: เริ่มที่ 0 คูณอะไรก็ได้ 0
    for i in range(1, n + 1):
        result = result * i
    return result


def first_multiple(n, k):
    while n % k != 0:                # บั๊ก 4: วนต่อเมื่อ "ยังหารไม่ลงตัว"
        n = n + 1
    return n


def average_of_evens(limit):
    total = 0
    count = 0
    for i in range(1, limit + 1):
        if i % 2 == 0:
            total = total + i
            count = count + 1        # บั๊ก 5: ต้องนับเฉพาะเลขคู่ (เยื้องเข้าไปใน if)
    if count == 0:
        return 0
    return total / count


def has_digit_seven(n):
    while n > 0:
        if n % 10 == 7:
            return True
        n = n // 10                  # บั๊ก 6: ลบ else: return False ออก ต้องดูครบทุกหลักก่อนตอบ False
    return False
