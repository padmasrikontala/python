subtotal = 0

number_of_products = int(input("How many products? "))

for i in range(1, number_of_products + 1):
    price = float(input(f"Enter price of product {i}: "))
    quantity = int(input(f"Enter quantity of product {i}: "))
    subtotal += price * quantity

if subtotal >= 1000:
    discount = subtotal * 0.10 
else:
    discount = 0

final_bill = subtotal - discount

print("Subtotal:", subtotal)
print("Discount:", discount)
print("Final bill:", final_bill)