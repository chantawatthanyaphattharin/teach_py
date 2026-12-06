# เฉลย LAB 01b · ตั้งชื่อตัวแปรให้ถูกกฎ (ชุดเพิ่มเติม 1: ประวัตินักศึกษา)
ANSWERS = {
    "first-name": "symbol",      # - ไม่ใช่ _ Python อ่านเป็น first ลบ name
    "2nd_year_gpa": "digit",     # ขึ้นต้นด้วยตัวเลข
    "student age": "space",      # มีช่องว่าง
    "pass": "keyword",           # คำสงวนของ Python (คำสั่งว่าง ๆ ที่ไม่ทำอะไร)
    "nickname2": "ok",           # มีตัวเลขได้ ขอแค่ไม่ขึ้นต้น
    "Major": "ok",               # ตัวใหญ่ใช้ได้ แต่ไม่ใช่ snake_case
}

# ชื่อใหม่ตั้งเองได้ ขอให้ถูกกฎ สื่อความหมาย และเป็น snake_case เช่น
first_name = "Somchai"       # หรือ given_name
second_year_gpa = 3.25       # หรือ gpa_year2
student_age = 19             # หรือ age
pass_score = 50              # หรือ passing_score
nickname2 = "Bank"           # ถูกอยู่แล้ว
Major = "CPE"                # ถูกอยู่แล้ว
major = "ISNE"               # คนละตัวกับ Major เพราะ Python แยกตัวเล็ก-ใหญ่

print(first_name, second_year_gpa, student_age, pass_score, nickname2, Major, major)
