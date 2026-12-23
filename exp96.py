menu = {
    "1": ("Burger", 150),
    "2": ("Pizza", 250),
    "3": ("Fries", 80),
    "4": ("Drink", 50)
}

total = 0

print("Menu:")
for number, (item, price) in menu.items():
    print(f"{number}. {item} - ₹{price}")

while True:
    choice = input("Enter item number (or 'done' to finish): ").lower()

    if choice == "done":
        break

    if choice in menu:
        quantity = int(input("Enter quantity: "))
        if quantity > 0:
            item, price = menu[choice]
            cost = price * quantity
            total += cost
            print(f"{item} x {quantity}: ₹{cost}")
        else:
            print("Quantity must be greater than zero.")
    else:
        print("Invalid item number.")

print(f"Final bill: ₹{total}")