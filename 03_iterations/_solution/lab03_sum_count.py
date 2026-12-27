# เฉลย LAB 03 · สะสมผลรวมและนับ
n = int(input("n: "))

total = 0
even_total = 0
count3 = 0

for i in range(1, n + 1):        # ต้อง n + 1 เพื่อให้รวม n
    total = total + i
    if i % 2 == 0:
        even_total = even_total + i
    if i % 3 == 0:               # if แยกกัน เพราะเลขเดียวกันอาจเป็นทั้งเลขคู่และหาร 3 ลงตัว
        count3 = count3 + 1

print("Sum 1 to", n, "=", total)  # พิมพ์หลังลูปจบ (ไม่เยื้อง)
print("Even sum =", even_total)
print("Multiples of 3 =", count3)
