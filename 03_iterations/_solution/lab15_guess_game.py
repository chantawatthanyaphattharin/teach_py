# เฉลย LAB 15 · เกมทายตัวเลข
secret = int(input("Secret number (friend types): "))
tries = 0

while tries < 7:
    guess_text = input("Guess: ")
    if not guess_text.isdigit():
        print("Please enter a number")
        continue                          # ไม่นับ กลับไปถามใหม่
    guess = int(guess_text)
    if guess < 1 or guess > 100:
        print("Out of range (1-100)")
        continue
    tries = tries + 1                     # นับเฉพาะการทายที่ถูกกติกา
    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
    else:
        print("Correct! Tries used:", tries)
        break

if tries == 7 and guess != secret:        # ออกจากลูปเพราะครบ 7 ครั้ง ไม่ใช่เพราะทายถูก
    print("Out of tries. The number was " + str(secret) + ".")
