# เฉลย LAB 14 · ตะแกรงเอราทอสเทนีส
def sieve(n):
    if n < 2:
        return []
    is_prime = [True] * (n + 1)
    is_prime[0] = False
    is_prime[1] = False

    i = 2
    while i * i <= n:                           # พ้นรากที่สองของ n แล้ว ตัวที่เหลือถูกขีดครบแล้ว
        if is_prime[i]:                         # ขีดเฉพาะพหุคูณของเลขที่ยังรอด (จำนวนเฉพาะ)
            for j in range(i * i, n + 1, i):    # เริ่ม i*i เพราะพหุคูณที่เล็กกว่าถูกเลขก่อนหน้าขีดไปแล้ว
                is_prime[j] = False
        i = i + 1

    primes = []
    for k in range(2, n + 1):
        if is_prime[k]:
            primes.append(k)
    return primes


print(sieve(49))
