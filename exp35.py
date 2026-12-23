num1=int(input("enter first number:"))
operator=input("enter an operator(+,-,*,/):")
num2=int(input("enter second number:"))
if operator == "+" :
    result = num1 + num2
elif operator == "-" :
    result = num1 - num2
elif operator == "*" :
    result = num1 * num2
elif operator == "/" :
    if num2 == 0:
        result="it is not divisible by zero"
    else:
        result = num1 / num2
else:
    result="invalid operator"
print("result:",result)

