r"""
🟢 LAB 01 · range() ทายลำดับตัวเลข                              (PDF หน้า 10–12)

range(start, stop, step) สร้างลำดับตัวเลข
    เริ่มที่ start (ไม่ใส่ = 0) · หยุด "ก่อน" ถึง stop (ไม่รวม stop) · กระโดดทีละ step (ไม่ใส่ = 1)

🧑 ทายว่าแต่ละบรรทัดได้ตัวเลขอะไรบ้าง ตอบเป็นข้อความ คั่นด้วยช่องว่าง
   เช่น list(range(3)) ตอบ "0 1 2"   ถ้าไม่มีตัวเลขเลย ตอบ ""
   ข้อสุดท้าย len(range(...)) ถามว่ามีกี่ตัว (= ลูปวิ่งกี่รอบ) ตอบเป็นตัวเลข เช่น 4

กติกา: พิมพ์คำตอบเอง ห้ามเขียนโค้ดคำนวณ
       ทายครบแล้วค่อยเปิด python พิมพ์ list(range(...)) ลองดูทีละข้อ

ตรวจ:  python check.py 1
"""
ANSWERS = {
    "list(range(5))": None,
    "list(range(1, 10))": None,
    "list(range(1, 10, 2))": None,
    "list(range(10, 1, -2))": None,
    "list(range(3, 8))": None,
    "list(range(5, 0, -1))": None,
    "list(range(0, 20, 5))": None,
    "list(range(4, 4))": None,
    "len(range(2, 20, 3))": None,
}
