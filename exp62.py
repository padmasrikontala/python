number = int(input("Enter a non-negative integer: "))

if number < 0:
    print("Enter a non-negative integer.")
else:
    original = number
    digits = len(str(number))
    total = 0

    while number > 0:
        digit = number % 10
        total += digit ** digits
        number //= 10

    if total == original:
        print("Armstrong number")
    else:
        print("Not an Armstrong number")