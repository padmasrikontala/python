usage = []

for day in range(1, 8):
    units = float(input(f"Enter electricity usage for day {day}: "))
    usage.append(units)

print("Total usage:", sum(usage))
print("Average daily usage:", sum(usage) / 7)
print("Maximum daily usage:", max(usage))