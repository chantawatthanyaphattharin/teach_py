r"""
🔴 LAB 15 · 🏆 เกมทายตัวเลข                                    (รวมทั้งบท)

เพื่อนคนที่ 1 พิมพ์เลขลับ (1–100) เพื่อนคนที่ 2 ทายได้ไม่เกิน 7 ครั้ง
แต่ละครั้งที่ทาย
    ไม่ใช่ตัวเลข            → Please enter a number      (ไม่นับเป็นการทาย)
    เลขนอก 1–100           → Out of range (1-100)       (ไม่นับเป็นการทาย)
    น้อยกว่าเลขลับ          → Too low
    มากกว่าเลขลับ           → Too high
    ถูก                    → Correct! Tries used: N    แล้วจบเกม
ทายผิดครบ 7 ครั้ง → Out of tries. The number was S.  แล้วจบเกม

    ป้อน 37 (เลขลับ), 50, abc, 25, 37
        Too high
        Please enter a number
        Too low
        Correct! Tries used: 3

กติกา: ใช้ while + break · ใช้ .isdigit() เช็กว่าเป็นตัวเลขก่อนแปลง

ตรวจ:  python check.py 15
"""
secret = int(input("Secret number (friend types): "))
tries = 0

# TODO: while ...
#           guess_text = input("Guess: ")
#           ...
