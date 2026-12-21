# เฉลย LAB 03c · เลขลงท้ายด้วย 0 และผลสอบ
num = int(input("Enter a number: "))

if num % 10 == 0:          # ลงท้ายด้วย 0 = หาร 10 ลงตัว
    print("Round number.")
else:
    print("Not a round number.")

score = float(input("Score: "))

if score >= 50:
    result = "Pass"
else:
    result = "Fail"

print("Result:", result)
