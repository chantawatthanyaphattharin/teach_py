# เฉลย LAB 04d · input() ให้ str เสมอ (ชุดเพิ่มเติม 3: เปรียบเทียบตัวเลข)
a = int(input("a: "))                          # บั๊ก 1-2: str เทียบกันทีละตัวอักษร
b = int(input("b: "))                          #   "10" > "9" เป็น False เพราะ "1" < "9"
print("a > b is", a > b)
print("max =", max(a, b))

temp = float(input("body temperature: "))      # บั๊ก 3: int("36.6") → ValueError ต้องใช้ float
print("fever is", temp >= 37.5)
