# เฉลย LAB 13b · ฟังก์ชันที่มีพารามิเตอร์ 1 ตัว
def double(n):                 # n คือพารามิเตอร์
    return n * 2


def to_kelvin(celsius):
    return celsius + 273.15


def make_tag(word):
    return "#" + word


answer = double(50)            # 50 คืออาร์กิวเมนต์ → n = 50 → 100
room = to_kelvin(30)           # ≈ 303.15
hashtag = make_tag("CMU")      # "#CMU"

print(answer, room, hashtag)
