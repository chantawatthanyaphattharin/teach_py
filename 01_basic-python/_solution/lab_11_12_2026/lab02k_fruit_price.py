# เฉลย LAB 02k · ตั้งชื่อให้สื่อความหมาย (ชุดเพิ่มเติม 10: ราคามังคุด)
total_price = float(input("paid (baht): "))    # v1: เงินที่จ่าย (ตัวตั้ง) · ป้อน 189
weight_kg = float(input("weight (kg): "))      # v2: น้ำหนัก (ตัวหาร) · ป้อน 2.35
price_per_kg = total_price / weight_kg         # v3: ≈ 80.4255 บาท/กก.
price_per_100g = price_per_kg / 10             # 1 กก. = 10 × 100 กรัม → ≈ 8.0426
price_per_kg_rounded = round(price_per_kg, 2)  # 80.43

print("price per kg =", price_per_kg)
print("price per 100 g =", price_per_100g)
print("price per kg (2 decimals) =", price_per_kg_rounded)
