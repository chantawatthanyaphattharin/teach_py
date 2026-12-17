# เฉลย LAB 15 · ตัวอย่างเกมผจญภัย (เรื่องของแต่ละคนไม่เหมือนกัน ขอแค่ครบ 5 ข้อ)
print("Welcome to my adventure game!")
print("You wake up in front of an old temple.")
choice = input("Go inside or walk away? (in/away) ")

if choice == "in":
    print("The door closes behind you. You see a golden box and a ladder.")
    action = input("Open the box or climb the ladder? (box/ladder) ")
    if action == "box":
        print("ENDING: A friendly ghost gives you a treasure map. You win!")
    elif action == "ladder":
        print("ENDING: You reach the roof and a balloon takes you home.")
    else:
        print("ENDING: You stand still until the lights go out.")
elif choice == "away":
    print("You walk into the forest and meet a hungry tiger.")
    action = input("Share your sandwich or run? (share/run) ")
    if action == "share":
        print("ENDING: The tiger becomes your best friend.")
    else:
        print("ENDING: You trip over a root. Game over.")
else:
    print("ENDING: You could not decide, so you went back to sleep.")

print("Thank you for playing!")
