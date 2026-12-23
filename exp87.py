basic_salary = float(input("Enter basic salary: "))
hra = float(input("Enter HRA: "))
allowances = float(input("Enter other allowances: "))
deductions = float(input("Enter deductions: "))
gross_salary = basic_salary + hra + allowances
net_salary = gross_salary - deductions
print("Gross salary:", gross_salary)
print("Deductions:", deductions)
print("Net salary:", net_salary)