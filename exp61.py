number=int(input("enter a number:"))
num1 = number
rev = 0
while number > 0:
    rem = number % 10
    rev = rev * 10 + rem
    number = number // 10
if num1 == rev:
    print("it is pallindrome")
else:
    print("it is not pallindrome")
