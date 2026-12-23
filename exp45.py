char=input("enter a character:")
if char.islower():
   print("it is lower case")
elif char.isupper():
   print("it is upper case")
elif char.isdigit():
   print("it is digit")
else:
    print("it is special character")
