r"""
🟢 LAB 03 · สะสมผลรวมและนับ                                  (PDF หน้า 23 Exercise 1)

รับตัวเลข n แล้วพิมพ์ 3 บรรทัด
    Sum 1 to n = ผลรวมของ 1 ถึง n
    Even sum = ผลรวมของเลขคู่ตั้งแต่ 2 ถึง n
    Multiples of 3 = จำนวนตัวเลขตั้งแต่ 1 ถึง n ที่หาร 3 ลงตัว

    ป้อน 10                         ป้อน 100
        Sum 1 to 10 = 55                Sum 1 to 100 = 5050
        Even sum = 30                   Even sum = 2550   ← คำตอบ Exercise 1 ในสไลด์
        Multiples of 3 = 3              Multiples of 3 = 33

กติกา: ใช้ลูป และตัวแปรสะสม (ห้ามใช้ sum() หรือ len())

ตรวจ:  python check.py 3
"""
n = int(input("n: "))

total = 0
even_total = 0
count3 = 0

# TODO: วนตั้งแต่ 1 ถึง n แล้วสะสมค่าทั้ง 3 ตัว

print("Sum 1 to", n, "=", total)
print("Even sum =", even_total)
print("Multiples of 3 =", count3)
