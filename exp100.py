name = input("Employee name: ")
attendance = float(input("Attendance percentage: "))
task_completion = float(input("Task completion percentage: "))
performance_score = float(input("Performance score (0–100): "))

if not all(0 <= value <= 100 for value in
           (attendance, task_completion, performance_score)):
    print("Percentages and performance score must be between 0 and 100.")
else:
    print("\nEmployee Performance Report")
    print("Name:", name)
    print(f"Attendance: {attendance:.1f}%")
    print(f"Task completion: {task_completion:.1f}%")
    print(f"Performance score: {performance_score:.1f}/100")

    if performance_score >= 85:
        rating = "Excellent"
    elif performance_score >= 70:
        rating = "Good"
    elif performance_score >= 50:
        rating = "Needs improvement"
    else:
        rating = "Unsatisfactory"

    print("Overall rating:", rating)