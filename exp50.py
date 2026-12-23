menu = {
    "burger": 150,
    "pizza": 250,
    "pasta": 200,
    "juice": 80
}

total = 0

print("Menu:")
for item, price in menu.items():
    print(f"{item.title()}: ₹{price}")

while True:
    item = input("\nEnter an item (or 'done' to finish): ").lower()

    if item == "done":
        break
    if item not in menu:
        print("Item not found.")
        continue

    try:
        quantity = int(input("Enter quantity: "))
        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue
    except ValueError:
        print("Please enter a whole-number quantity.")
        continue

    total += menu[item] * quantity

if total >= 1000:
    discount_rate = 0.10
elif total >= 500:
    discount_rate = 0.05
else:
    discount_rate = 0

discount = total * discount_rate
final_amount = total - discount

print("\n--- Bill ---")
print(f"Order total: ₹{total:.2f}")
print(f"Discount ({discount_rate:.0%}): ₹{discount:.2f}")
print(f"Amount to pay: ₹{final_amount:.2f}")