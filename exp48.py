income = float(input("Enter annual income: "))

if income <= 300_000:
    tax = 0
elif income <= 600_000:
    tax = (income - 300_000) * 0.05
else:
    tax = (300_000 * 0.05) + (income - 600_000) * 0.10
print("income tax:",tax)