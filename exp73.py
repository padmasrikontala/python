number = input("Enter a number: ")
for digit in "0123456789":
    count = number.count(digit)
    if count > 0:
        print(digit, "appears", count, "time(s)")