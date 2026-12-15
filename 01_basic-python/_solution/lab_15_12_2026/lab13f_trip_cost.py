# เฉลย LAB 13f · รวมทุกอย่าง: ค่าน้ำมันไปเที่ยวหารกัน
def fuel_needed(distance_km, km_per_liter):
    return distance_km / km_per_liter


def trip_cost_per_person(distance_km, km_per_liter, fuel_price, people):
    liters = fuel_needed(distance_km, km_per_liter)   # ส่งต่ออาร์กิวเมนต์ 2 ตัวให้ครบ
    return liters * fuel_price / people


distance = float(input("distance (km): "))
efficiency = float(input("km per liter: "))
price = float(input("fuel price per liter: "))
friends = int(input("people: "))

cost = trip_cost_per_person(distance, efficiency, price, friends)   # ส่งครบ 4 ตัว เรียงตามลำดับพารามิเตอร์
print("Cost per person:", round(cost, 2))
