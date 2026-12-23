a = abs(int(input("Enter the first number: ")))
b = abs(int(input("Enter the second number: ")))

while b != 0:
    a, b = b, a % b

print("GCD:", a)