"""
🟡 LAB 07e · ตั๋วหนัง (กติกาหลายข้อ ⭐⭐⭐⭐)      ชุดเพิ่มเติม 4 จาก LAB 07 · 27 ธ.ค. 2026

เรื่องราว
    โรงหนังคิดราคาตามกติกา ตรวจจากข้อ 1 ลงมา เข้าข้อไหนก่อนใช้ราคานั้นทันที

    ลำดับ  กติกา                                                       ราคา
      1    ราคาพิเศษสำหรับเด็กอายุต่ำกว่า 12 ปี และผู้สูงอายุ 60 ปีขึ้นไป      80
      2    นักเรียน (ตอบ yes) ที่มาดูวันพุธ (wed)                          100
      3    วันเสาร์ (sat) และวันอาทิตย์ (sun)                             200
      4    นอกนั้น                                                      160

ระวัง
    กติกาข้อ 1 และข้อ 3 เขียนคำว่า "และ" ในภาษาไทย แต่ในโค้ดอาจไม่ใช่ and
    ถามตัวเองทุกข้อว่า "คน 1 คน (หรือวัน 1 วัน) ต้องผ่านกี่ข้อ"

ตัวอย่าง
    ป้อน 8, yes, sat          ป้อน 20, yes, wed         ป้อน 20, yes, sun
        Ticket: 80 baht           Ticket: 100 baht          Ticket: 200 baht
        Enjoy the movie!          Enjoy the movie!          Enjoy the movie!

กติกา
    - ใช้ if-elif-else ชุดเดียว 4 ทาง
    - ใช้ทั้ง and และ or
    - Enjoy the movie! ต้องพิมพ์ทุกครั้ง

ตรวจ:  python check.py 7e
"""
age = int(input("Age: "))
student = input("Student? (yes/no): ")
day = input("Day (mon/tue/wed/thu/fri/sat/sun): ")

# TODO: if-elif-else 4 ทาง พิมพ์ Ticket: ... baht

print("Enjoy the movie!")
