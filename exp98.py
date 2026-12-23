balance = 0.0

while True:
    print("\n1. Add money")
    print("2. Spend money")
    print("3. Check balance")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        amount = float(input("Amount to add: "))
        if amount > 0:
            balance += amount
            print("Money added.")
        else:
            print("Enter an amount greater than zero.")

    elif choice == "2":
        amount = float(input("Amount to spend: "))
        if amount <= 0:
            print("Enter an amount greater than zero.")
        elif amount > balance:
            print("Not enough money in the wallet.")
        else:
            balance -= amount
            print("Payment completed.")

    elif choice == "3":
        print(f"Wallet balance: ₹{balance:.2f}")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Try again.")