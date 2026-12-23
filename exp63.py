number=int(input("enter a number"))
count = 0
for i in range(1,number+1) :
      if number % i == 0:
        count=count+1
if count == 2:
        print("it is a prime")
else:
        print("it is not a prime")

