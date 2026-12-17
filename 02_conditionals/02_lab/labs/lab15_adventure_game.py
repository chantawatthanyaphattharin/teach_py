"""
🔴 LAB 15 · 🏆 Choose Your Own Adventure                     (PDF หน้า 44–47)

แต่งเกมผจญภัยแบบข้อความเป็นเรื่องของตัวเอง ทำคนเดียวหรือกลุ่ม 2–3 คน
โค้ดข้างล่างเป็นแค่ตัวอย่างสั้น ๆ ลบแล้วแต่งใหม่ได้ทั้งหมด

เกมต้องมี
  1. ถามผู้เล่นด้วย input() อย่างน้อย 2 ครั้งในเส้นทางเดียวกัน (คำตอบแรกพาไปคำถามที่สอง)
  2. ใช้ if, elif, else ครบ และมี if ซ้อน if
  3. ทุกเส้นทางจบด้วยบรรทัดที่ขึ้นต้นว่า  ENDING:  เพียง 1 บรรทัด
     และมีตอนจบไม่ซ้ำกันอย่างน้อย 4 แบบ
  4. ถ้าผู้เล่นพิมพ์คำตอบมั่ว เกมต้องไม่พัง และมีตอนจบให้ด้วย
  5. บรรทัดสุดท้ายของเกมพิมพ์เหมือนกันทุกเส้นทาง เช่น Thank you for playing!

ตัวตรวจจะลองเล่นเกมของคุณทุกเส้นทางเอง โดยอ่านคำตอบที่เกมรู้จักจากโค้ด (เช่น choice == "left")

ตรวจ:  python check.py 15
"""
print("Welcome to my adventure game!")
print("You wake up in front of an old temple.")
choice = input("Go inside or walk away? (in/away) ")

# TODO: แต่งเรื่องต่อให้ครบ 5 ข้อ
if choice == "in":
    print("The door closes behind you.")
    print("ENDING: You are trapped in the temple.")

print("Thank you for playing!")
