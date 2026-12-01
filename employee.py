name = input("Enter employee name: ")
name=input("enter another employee name:")
working = int(input("Enter total working days: "))
attended = int(input("Enter days attended: "))

percentage = (attended / working) * 100

print("Employee Name:", name)
print("Attendance Percentage:", percentage)

if percentage >= 75:
    print("Attendance Requirement Satisfied")
else:
    print("Attendance Requirement Not Satisfied")
