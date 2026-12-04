# เฉลย LAB 16 · Scope ทายผลลัพธ์
ANSWERS = {
    "s1": "8",                          # x = 5 ใน f เป็น local
    "s2": "10",                         # value ใน f เป็นอีกตัว และไม่ได้ return
    "s3": "x = 4\nz = 4\nx = 3\ny = 2",
    "s4": "5",                          # ค่า default ถูกคำนวณตอน def (ตอนนั้น i = 5)
    "s5": "101101",                     # "101" * 2
    "s6": "a 101, b CS",                # {1} คือตัวที่ 2, {0} คือตัวแรก
    "s7": "2",                          # inc(count) บรรทัดกลางไม่ได้เก็บค่า
}


def apply_bonus(score, bonus=20):
    return score + bonus


score = 70
final_score = apply_bonus(score)
print("final_score =", final_score)
