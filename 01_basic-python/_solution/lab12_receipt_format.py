# เฉลย LAB 12 · print + format ใบเสร็จ
item = input("Item: ")
price = float(input("Price: "))
qty = int(input("Qty: "))

print("{:*^30}".format(" RECEIPT "))
print("{:<14}{:>5}{:>11}".format("Item", "Qty", "Price"))
print("-" * 30)
print("{:<14}{:>5}{:>11.2f}".format(item, qty, price))
print("-" * 30)
print("{:<19}{:>11.2f}".format("Total", price * qty))
print("=" * 30)
print("Thank", "you", "for", "coming", sep="-")
print("Paid", end=" ")
print("in full")

# ส่วน B · เปอร์เซ็นต์: {:.2%} คูณ 100 และเติม % ให้เอง
points = 19
total = 22
score_text = "Correct answers: {:.2%}".format(points / total)
