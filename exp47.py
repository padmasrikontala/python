pin=91009
balance=20000
amount=int(input("enter an amount:"))
pin=int(input("enter a pin:"))
if pin != 91009:
    print("incorrect pin")
elif amount < 0:
    print("enter a valid amount")
else:
    print("withdrawl successfull")
    
