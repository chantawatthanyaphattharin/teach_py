"""
🔴 LAB 16 · Scope ทายผลลัพธ์                                 (PDF หน้า 64–66, ข้อ 1 · 5 · 10)

ส่วน A · 🧑 ทายว่าแต่ละโปรแกรม print อะไร (ตอบเป็นข้อความ)
         ถ้ามีหลายบรรทัด ใช้ \n คั่น เช่น "x = 1\ny = 2"

# s1                       # s2                       # s4
x = 8                      def f(value):              i = 5
def f():                       value += 20            def f(arg=i):
    x = 5                  value = 10                     print(arg)
f()                        f(value)                   i = 6
print(x)                   print(value)               f()

# s3                                   # s5
def f(x):                              def mystery():
    y = 1                                  x = 2
    x = x + y                              y = "101"
    print("x =", x)                        print(y * x)
    return x                           mystery()
x = 3
y = 2                                  # s6
z = f(x)                               x = "CS"
print("z =", z)                        y = 101
print("x =", x)                        print("a {1}, b {0}".format(x, y))
print("y =", y)
                                       # s7
                                       def inc(n):
                                           return n + 1
                                       count = 0
                                       count = inc(count)
                                       inc(count)
                                       count = inc(count)
                                       print(count)

ส่วน B · apply_bonus ข้างล่าง "บวกคะแนนแล้ว" แต่คะแนนไม่เปลี่ยน ทำไม?
         แก้ให้ return ค่าใหม่ แล้วเก็บผลใน final_score (ต้องได้ 90)

ตรวจ:  python check.py 16
"""
ANSWERS = {
    "s1": None,
    "s2": None,
    "s3": None,
    "s4": None,
    "s5": None,
    "s6": None,
    "s7": None,
}


def apply_bonus(score, bonus=20):
    score = score + bonus          # 😵 เปลี่ยนแค่ตัวแปร local


score = 70
apply_bonus(score)
final_score = score                # 😵 ยังเป็น 70
print("final_score =", final_score)
