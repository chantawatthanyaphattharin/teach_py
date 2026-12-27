# เฉลย LAB 07 · รหัสผ่าน 3 ครั้ง
PASSWORD = "python"
logged_in = False

for attempt in range(1, 4):              # ลองครั้งที่ 1, 2, 3
    text = input("Password: ")
    if text == PASSWORD:
        print("Welcome!")
        logged_in = True
        break                            # ถูกแล้วออกจากลูปทันที ไม่ถามต่อ
    print("Wrong password.", 3 - attempt, "tries left.")

if not logged_in:                        # ออกจากลูปเพราะครบ 3 ครั้ง ไม่ใช่เพราะ break
    print("Account locked.")
