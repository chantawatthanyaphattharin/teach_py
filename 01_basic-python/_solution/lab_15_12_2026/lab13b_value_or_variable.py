# เฉลย LAB 13b · ส่งค่า หรือส่งตัวแปร เข้าไปในฟังก์ชัน
# ส่วน A
def square(n):                 # n คือพารามิเตอร์
    return n * n


def make_tag(word):            # word คือพารามิเตอร์
    return "#" + word


# ส่วน B
a = square(7)                  # ส่งค่า 7 ตรง ๆ → n = 7 → 49

side = 12                      # ประกาศตัวแปรก่อน
b = square(side)               # ส่งตัวแปร side → n = 12 → 144

subject = "Python"
tag = make_tag(subject)        # ส่งตัวแปร subject → word = "Python" → "#Python"

print(a, b, tag)

# ส่วน C
ANSWERS = {
    "square(side) → n ได้ค่า": 12,
    "make_tag(subject) → word ได้ค่า": "Python",
}
