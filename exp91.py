plans = {
    "1": ("Basic", 199),
    "2": ("Standard", 399),
    "3": ("Premium", 599)
}

print("Recharge plans:")
for number, (name, amount) in plans.items():
    print(f"{number}. {name} - ₹{amount}")

choice = input("Select a plan (1-3): ")

if choice in plans:
    name, amount = plans[choice]
    print(f"You selected {name}. Amount to pay: ₹{amount}")
else:
    print("Invalid plan selection.")