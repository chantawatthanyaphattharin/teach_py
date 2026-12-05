# เฉลย LAB 01 · ตั้งชื่อตัวแปรให้ถูกกฎ
ANSWERS = {
    "123MyID": "digit",        # ขึ้นต้นด้วยตัวเลข
    "mylife@CMU": "symbol",    # มี @
    "Pin number": "space",     # มีช่องว่าง
    "class": "keyword",        # คำสงวนของ Python
    "_ThinkBig": "ok",         # ขึ้นต้นด้วย _ ได้
    "Dorm_number": "ok",
}

# ชื่อใหม่ตั้งเองได้ ขอให้ถูกกฎ สื่อความหมาย และเป็น snake_case เช่น
my_id = 650510123          # หรือ student_id
mylife_cmu = "fun"         # หรือ life_at_cmu
pin_number = 4321          # หรือ pin_code
class_code = "204217"      # หรือ course_code
_ThinkBig = True           # ถูกอยู่แล้ว
Dorm_number = 7            # ถูกอยู่แล้ว
dorm_number = 8            # คนละตัวกับ Dorm_number เพราะ Python แยกตัวเล็ก-ใหญ่

print(my_id, mylife_cmu, pin_number, class_code, _ThinkBig, Dorm_number, dorm_number)
