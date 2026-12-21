# เฉลย LAB 02g · ใส่รหัส ATM
pin = input("PIN: ")
tries_left = 3

if pin != "4321":          # input() ให้ str จึงต้องเทียบกับข้อความ "4321"
    print("Wrong PIN!")
    tries_left = 2

print("Tries left:", tries_left)
print("Please take your card.")
