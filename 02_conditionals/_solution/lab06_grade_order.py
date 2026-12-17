# เฉลย LAB 06 · ตัดเกรด ลำดับเงื่อนไขสำคัญ
ANSWERS = {
    "grade_95_before": "D",   # 95 >= 50 จริงตั้งแต่เงื่อนไขแรก จบเลย
    "grade_40_before": "F",
}


def grade(score):
    if score < 0 or score > 100:
        return "invalid"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"
