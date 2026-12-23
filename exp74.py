number = abs(int(input("Enter a number: ")))
last_digit = number % 10
while number >= 10:
    number //= 10
first_digit = number
print("First digit:", first_digit)
print("Last digit:", last_digit)