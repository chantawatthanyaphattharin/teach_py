"""
🔴 LAB 17 · Unpacking อาร์กิวเมนต์และค่าคืน                    (PDF Outline: Unpacking arguments/returns)

ฟังก์ชันคืนค่าหลายตัวพร้อมกันได้ (ได้เป็น tuple) และ "แกะ" ใส่หลายตัวแปรได้
    def two(): return 1, 2
    a, b = two()           # a = 1, b = 2
และแกะ tuple/dict ไปเป็นอาร์กิวเมนต์ได้ด้วย * และ **
    nums = (3, 4)          f(*nums)  ≡ f(3, 4)
    d = {"x": 1, "y": 2}   f(**d)    ≡ f(x=1, y=2)

เขียนฟังก์ชัน
  min_max(a, b, c)     → (ค่าน้อยสุด, ค่ามากสุด)          min_max(3, 9, 1)  → (1, 9)
  split_time(seconds)  → (h, m, s)                       split_time(3725)  → (1, 2, 5)
  total_seconds(h, m, s) → วินาทีรวม                      total_seconds(1, 2, 5) → 3725
  swap(a, b)           → (b, a)
  hyp_from_pair(pair)  → แกะ pair ส่งให้ hypotenuse       hyp_from_pair((3, 4)) → 5.0
  area_from_dict(d)    → แกะ d ส่งให้ area_rect           area_from_dict({"width": 3, "height": 4}) → 12
  (สองตัวนี้ห้ามเขียน pair[0] หรือ d["width"] ให้ใช้การแกะด้วย * หรือ **)
แล้วสร้าง h, m, s จาก split_time(3725) ในบรรทัดเดียว

ตรวจ:  python check.py 17
"""


def hypotenuse(a, b):
    return ((a ** 2) + (b ** 2)) ** 0.5


def area_rect(width, height):
    return width * height


def min_max(a, b, c):
    pass  # TODO


def split_time(seconds):
    pass  # TODO


def total_seconds(h, m, s):
    pass  # TODO


def swap(a, b):
    pass  # TODO


def hyp_from_pair(pair):
    pass  # TODO: แกะ tuple


def area_from_dict(d):
    pass  # TODO: แกะ dict


h = m = s = None   # TODO: แกะค่าจาก split_time(3725)
print(h, m, s)
