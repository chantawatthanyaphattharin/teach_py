# เฉลย LAB 09 · ลวดลายด้วยลูปซ้อน
n = int(input("n: "))

for i in range(1, n + 1):            # ลูปนอก: บรรทัดที่ 1..n
    for j in range(i):               # ลูปใน: พิมพ์ i ซ้ำ i ครั้ง
        print(i, end="")
    print()                          # จบบรรทัด (อยู่ในลูปนอก แต่นอกลูปใน)

for k in range(n, 0, -1):            # n, n-1, ..., 1
    for j in range(k):
        print("*", end="")
    print()
