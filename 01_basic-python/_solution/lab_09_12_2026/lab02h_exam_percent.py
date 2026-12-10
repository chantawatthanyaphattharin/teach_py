# เฉลย LAB 02h · ตั้งชื่อให้สื่อความหมาย (ชุดเพิ่มเติม 7: คะแนนสอบ)
score = 83                                     # d: คะแนนที่ได้ (ตัวตั้ง)
full_score = 120                               # e: คะแนนเต็ม (ตัวหาร)
percent = score / full_score * 100             # f: ≈ 69.1667 %
missed = full_score - score                    # 37 คะแนน
percent_rounded = round(percent, 1)            # 69.2

print("percent =", percent)
print("missed =", missed)
print("percent (1 decimal) =", percent_rounded)
