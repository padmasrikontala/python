principal = float(input("Enter principal amount: "))
rate = float(input("Enter annual interest rate (%): "))
time = float(input("Enter time in years: "))

simple_interest = principal * rate * time / 100
compound_amount = principal * (1 + rate / 100) ** time
compound_interest = compound_amount - principal

print(f"Simple interest: {simple_interest:.2f}")
print(f"Compound interest: {compound_interest:.2f}")
print(f"Compound amount: {compound_amount:.2f}")