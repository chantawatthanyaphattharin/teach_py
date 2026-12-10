# เฉลย LAB 04c · input() ให้ str เสมอ (ชุดเพิ่มเติม 2: ร้านกาแฟ)
cups = int(input("cups: "))                    # บั๊ก 1: "3" * 45 = "333...3" (45 ตัว)
print("total price =", cups * 45)

paid = int(input("paid: "))                    # บั๊ก 2: str - str → TypeError
print("change =", paid - cups * 45)

weight = float(input("coffee beans (kg): "))   # บั๊ก 3: "0.25" * 1000 = ทำซ้ำข้อความ
print("beans in grams =", weight * 1000)
