# เฉลย LAB 04b · input() ให้ str เสมอ (ชุดเพิ่มเติม 1: อายุและคะแนน)
birth = int(input("Birth year (B.E.): "))      # บั๊ก 1: int - str → TypeError
print("Age in 2569 is", 2569 - birth)

midterm = int(input("midterm: "))              # บั๊ก 2: "35" + "42" = "3542"
final = int(input("final: "))
print("total =", midterm + final)

height = float(input("height (m): "))          # บั๊ก 3: "1.72" * 100 = ทำซ้ำข้อความ 100 ครั้ง
print("height in cm =", height * 100)
