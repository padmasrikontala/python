units = float(input("Enter units consumed: "))

if units < 0:
    print("Units cannot be negative.")
else:
    if units <= 100:
        bill = units * 1.50
    elif units <= 200:
        bill = 100 * 1.50 + (units - 100) * 2.50
    else:
        bill = 100 * 1.50 + 100 * 2.50 + (units - 200) * 4.00

    print(f"Electricity bill: ${bill:.2f}")