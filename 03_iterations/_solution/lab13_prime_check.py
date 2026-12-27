# เฉลย LAB 13 · จำนวนเฉพาะ แบบลองหาร
def is_prime(n):
    if n < 2:                       # 0, 1 และเลขติดลบ ไม่ใช่จำนวนเฉพาะ
        return False
    d = 2
    while d * d <= n:               # ถ้า n มีตัวหาร จะต้องมีตัวหนึ่งที่ไม่เกินรากที่สองของ n
        if n % d == 0:
            return False            # เจอตัวหารเดียวก็พอ ออกจากฟังก์ชันทันที
        d = d + 1
    return True                     # ลองครบแล้วไม่มีตัวไหนหารลงตัว


def count_primes(n):
    count = 0
    for k in range(2, n + 1):
        if is_prime(k):
            count = count + 1
    return count


n = int(input("Up to: "))
for k in range(2, n + 1):
    if is_prime(k):
        print(k, end=" ")
print()
print("Count:", count_primes(n))
