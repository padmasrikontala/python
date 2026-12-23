total_days = int(input("Enter total working days: "))
absent_days = int(input("Enter absent days: "))

if total_days <= 0 or absent_days < 0 or absent_days > total_days:
    print("Please enter valid day counts.")
else:
    present_days = total_days - absent_days
    attendance_percentage = present_days / total_days * 100

    print("Present days:", present_days)
    print("Absent days:", absent_days)
    print(f"Attendance: {attendance_percentage:.2f}%")