"""
🟡 LAB 13b · ฟังก์ชันที่มีพารามิเตอร์ 1 ตัว (ชุดวันที่ 15 ธ.ค. 2026 ข้อ 1)   (PDF หน้า 40–59 · ทฤษฎี T8)

  พารามิเตอร์ (parameter)  = ชื่อตัวแปรในวงเล็บตอนประกาศ   def double(n):   ← n คือพารามิเตอร์
  อาร์กิวเมนต์ (argument)  = ค่าที่ส่งเข้าไปตอนเรียกใช้      double(21)       ← 21 คืออาร์กิวเมนต์
  ประกาศพารามิเตอร์ไว้กี่ตัว ตอนเรียกต้องส่งอาร์กิวเมนต์ให้ครบเท่านั้น

ส่วน A · เขียนฟังก์ชัน 3 ตัว แต่ละตัวมีพารามิเตอร์ 1 ตัว และ return ผล (ห้าม print ในฟังก์ชัน)
  double(n)             คืนค่า n คูณ 2                          double(21)         → 42
  to_kelvin(celsius)    แปลงองศาเซลเซียสเป็นเคลวิน (บวก 273.15)   to_kelvin(25)      → 298.15
  make_tag(word)        คืนข้อความที่มี # นำหน้าคำ                make_tag("python") → "#python"

ส่วน B · เรียกใช้ฟังก์ชันจากส่วน A ส่งอาร์กิวเมนต์ให้ครบ แล้วเก็บผลในตัวแปร
  answer   = ผลของ double เมื่อส่ง 50
  room     = ผลของ to_kelvin เมื่อส่ง 30
  hashtag  = ผลของ make_tag เมื่อส่ง "CMU"
  แล้ว print ทั้ง 3 ตัวออกมา

ตรวจ:  python check.py 13b
"""


def double(n):
    pass  # TODO


def to_kelvin(celsius):
    pass  # TODO


def make_tag(word):
    pass  # TODO


answer = None   # TODO
room = None     # TODO
hashtag = None  # TODO

# TODO: print answer, room, hashtag
