# เฉลย LAB 17 · Unpacking อาร์กิวเมนต์และค่าคืน
def min_max(a, b, c):
    return min(a, b, c), max(a, b, c)


def split_time(seconds):
    return seconds // 3600, seconds % 3600 // 60, seconds % 60


def total_seconds(h, m, s):
    return h * 3600 + m * 60 + s


def swap(a, b):
    return b, a


def hypotenuse(a, b):
    return ((a ** 2) + (b ** 2)) ** 0.5


def hyp_from_pair(pair):
    return hypotenuse(*pair)          # (3, 4) → hypotenuse(3, 4)


def area_rect(width, height):
    return width * height


def area_from_dict(d):
    return area_rect(**d)             # {"width": 3, "height": 4} → area_rect(width=3, height=4)


h, m, s = split_time(3725)
print(h, m, s)
