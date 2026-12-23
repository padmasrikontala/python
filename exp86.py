marks = []
for i in range(1, 6):
    mark = float(input(f"Enter mark for subject {i}: "))
    marks.append(mark)
total = sum(marks)
average = total / 5
if any(mark < 35 for mark in marks):
    grade = "F"
    result = "Fail"
elif average >= 90:
    grade = "A"
    result = "Pass"
elif average >= 75:
    grade = "B"
    result = "Pass"
elif average >= 60:
    grade = "C"
    result = "Pass"
elif average >= 35:
    grade = "D"
    result = "Pass"
else:
    grade = "F"
    result = "Fail"

print("Total:", total)
print("Average:", average)
print("Grade:", grade)
print("Result:", result)