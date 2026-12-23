late_days = int(input("Enter number of late-return days: "))

if late_days <= 0:
    fine = 0
elif late_days <= 5:
    fine = late_days * 1
elif late_days <= 10:
    fine = 5 * 1 + (late_days - 5) * 2
else:
    fine = 5 * 1 + 5 * 2 + (late_days - 10) * 5

print(f"Fine: ₹{fine}")