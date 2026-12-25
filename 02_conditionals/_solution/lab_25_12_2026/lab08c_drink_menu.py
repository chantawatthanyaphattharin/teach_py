# เฉลย LAB 08c · ตู้กดเครื่องดื่ม (if ซ้อน if ⭐⭐)
drink = input("hot or cold? ")

if drink == "hot":
    size = input("Size (S/L): ")
    if size == "L":
        print("Price: 50 baht")
    else:                              # พิมพ์อย่างอื่นนอกจาก L ถือว่าเป็น S
        print("Price: 40 baht")
elif drink == "cold":
    size = input("Size (S/L): ")       # ทาง cold ถามขนาดของตัวเอง
    if size == "L":
        print("Price: 60 baht")
    else:
        print("Price: 45 baht")
else:                                  # ไม่ใช่ทั้ง hot และ cold → ไม่ถามขนาด
    print("Unknown drink.")

print("Thank you!")
