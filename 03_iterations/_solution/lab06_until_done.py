# เฉลย LAB 06 · รับตัวเลขจนพิมพ์ done
total = 0
count = 0

while True:
    text = input("Enter a number: ")
    if text == "done":               # เช็ก done ก่อน ไม่งั้น int("done") จะพัง
        break
    if text.isdigit():
        total = total + int(text)
        count = count + 1
    else:
        print("Invalid input")

if count > 0:                        # กันหารด้วย 0
    print(total, count, total / count)
else:
    print("No numbers entered")
