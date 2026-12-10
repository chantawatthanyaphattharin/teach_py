"""
🟢 LAB 04b · input() ให้ str เสมอ (ชุดเพิ่มเติม 1: อายุและคะแนน)   (PDF หน้า 56)

โปรแกรมนี้มีบั๊ก 3 จุด เพราะลืมว่า input() คืนค่าเป็น str เสมอ
ปีเกิดและคะแนนเป็นจำนวนเต็ม ส่วนความสูงมีทศนิยม
แก้ให้รันแล้วได้ผลแบบนี้ (ป้อน 2549, 35, 42, 1.72)

    Age in 2569 is 20
    total = 77
    height in cm = 172.0

ตรวจ:  python check.py 4b
"""
birth = input("Birth year (B.E.): ")
print("Age in 2569 is", 2569 - birth)        # 💥 TypeError

midterm = input("midterm: ")
final = input("final: ")
print("total =", midterm + final)            # 😵 ได้ 3542 ไม่ใช่ 77

height = input("height (m): ")
print("height in cm =", height * 100)        # 😵 ได้ 1.721.721.72... ยาวเหยียด
