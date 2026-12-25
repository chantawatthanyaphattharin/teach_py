r"""
🟢 LAB 08c · ตู้กดเครื่องดื่ม (if ซ้อน if ⭐⭐ ซ้อนได้ทั้งสองฝั่ง)      ชุดเพิ่มเติม 2 จาก LAB 08 · 25 ธ.ค. 2026

เรื่องราว
    ตู้กดถามว่าเอาเครื่องดื่ม "hot" (ร้อน) หรือ "cold" (เย็น)
    แล้วถามขนาด "L" (ใหญ่) ถ้าพิมพ์อย่างอื่นถือว่าเป็นขนาดเล็ก S

                  ขนาด S    ขนาด L
        hot        40        50
        cold       45        60

    ถ้าพิมพ์เครื่องดื่มที่ตู้ไม่รู้จัก (เช่น tea) ให้พิมพ์ Unknown drink. แล้วไม่ต้องถามขนาด

ของใหม่ในข้อนี้
    ข้อ 08b มี if ซ้อนอยู่ฝั่งเดียว  ข้อนี้มี if ซ้อนอยู่ "ในทั้งทาง hot และทาง cold"
    แต่ละทางถามขนาดของตัวเอง และมีราคาของตัวเอง

              drink ?
       /         |          \
     hot        cold       อื่น ๆ
      |          |            |
   ถามขนาด     ถามขนาด    Unknown drink.
   L ? 50:40   L ? 60:45

ตัวอย่าง
    ป้อน hot, L          ป้อน cold, S          ป้อน tea
        Price: 50 baht       Price: 45 baht        Unknown drink.
        Thank you!           Thank you!            Thank you!

กติกา
    - ถามขนาดเฉพาะตอนที่เป็น hot หรือ cold
    - ใช้ if-elif-else ชั้นนอก และมี if-else ซ้อนอยู่ในทาง hot และทาง cold
    - เทียบข้อความต้องอยู่ในเครื่องหมายคำพูด เช่น drink == "hot"

ตรวจ:  python check.py 8c
"""
drink = input("hot or cold? ")

if drink == "hot":
    size = input("Size (S/L): ")
    # TODO: ถ้า size เป็น "L" พิมพ์ Price: 50 baht นอกนั้นพิมพ์ Price: 40 baht

# TODO: ทาง cold (elif) ถามขนาดแล้วพิมพ์ราคา 60 หรือ 45

# TODO: ทางที่เหลือ (else) พิมพ์ Unknown drink.

print("Thank you!")
