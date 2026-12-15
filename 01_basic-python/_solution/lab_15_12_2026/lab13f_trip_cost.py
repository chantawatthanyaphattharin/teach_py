# เฉลย LAB 13f · รวมทุกอย่าง: รับค่า → เก็บในตัวแปร → ส่งตัวแปรเข้าฟังก์ชัน
# ส่วน A
def fuel_needed(distance_km, km_per_liter):
    return distance_km / km_per_liter


def trip_cost_per_person(distance_km, km_per_liter, fuel_price, people):
    liters = fuel_needed(distance_km, km_per_liter)    # ส่งพารามิเตอร์ของตัวเองต่อเข้าไปให้ครบ 2 ตัว
    return liters * fuel_price / people


# ส่วน B
distance = float(input("distance (km): "))
efficiency = float(input("km per liter: "))
price = float(input("fuel price per liter: "))
friends = int(input("people: "))

cost = trip_cost_per_person(distance, efficiency, price, friends)   # ครบ 4 ตัว เรียงตามพารามิเตอร์
print("Cost per person:", round(cost, 2))

# ส่วน C
ANSWERS = {
    "km_per_liter ได้ค่าจากตัวแปร": "efficiency",
    "people ได้ค่าจากตัวแปร": "friends",
}
