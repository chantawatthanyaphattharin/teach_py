# เฉลย LAB 04c · ค่าส่งพัสดุตามน้ำหนัก
weight = float(input("Parcel weight (kg): "))

if weight < 1:
    shipping = 30
elif weight < 5:           # มาถึงตรงนี้แปลว่าหนักตั้งแต่ 1 แน่นอน
    shipping = 60
else:
    shipping = 120

print("Shipping:", shipping, "baht")
print("Thank you")
