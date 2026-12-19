# เฉลย LAB 02b · ค่าส่งของออนไลน์
total = float(input("Order total (baht): "))
shipping = 0

if total <= 300:
    print("Small order!")
    shipping = 40

print("Shipping:", shipping, "baht")
print("Thank you for shopping.")
