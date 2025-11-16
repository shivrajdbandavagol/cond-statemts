# --------------------------------------------
# College Attendance Evaluation System
# --------------------------------------------
# This project uses decision-making concepts:
# if, elif, else, nested if, and/or conditions
# --------------------------------------------

print("\n--- College Attendance Evaluation System ---\n")

# Input Section
try:
    total_classes = int(input("Enter total classes conducted: "))
    attended_classes = int(input("Enter number of classes attended: "))

    if total_classes <= 0 or attended_classes < 0:
        print("Invalid input. Classes cannot be negative.")
        exit()

    if attended_classes > total_classes:
        print("Attended classes cannot be greater than total.")
        exit()

    medical = input("Do you have a medical certificate? (yes/no): ").strip().lower()
    dean = input("Do you have dean approval? (yes/no): ").strip().lower()

except ValueError:
    print("Please enter valid numbers.")
    exit()

# Convert conditions to Boolean
has_medical = (medical == "yes")
has_dean = (dean == "yes")

# Calculate attendance percentage
attendance_percent = (attended_classes / total_classes) * 100

print(f"\nAttendance Percentage: {attendance_percent:.2f}%")

print("\n--- Result ---")

# Decision-Making Logic
if attendance_percent >= 75:
    print("Status: Eligible for Exams (Good Attendance)")

elif 60 <= attendance_percent < 75:
    if has_medical or has_dean:
        print("Status: Conditionally Eligible (Approval Granted)")
    else:
        print("Status: Not Eligible (Approval Required)")

else:  # Below 60%
    if has_medical and has_dean:
        print("Status: Conditionally Eligible (Special Approval Granted)")
    else:
        print("Status: Not Eligible (Very Low Attendance)")

print("\n---------------------------------------------")
