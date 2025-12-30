
# -------------------------------------------------------------
# Name: Jhalak Choudhary
# Date: 08-Nov-2025
# Roll no.: KRMU2532485
# Assignment Title: Attendance Tracker - Assignment 01
# Course: Programming for Problem Solving Using Python (ETCCPP171)
# -------------------------------------------------------------

from datetime import datetime

print("\nWelcome to the Attendance Tracker!")
print("This tool helps record student attendance efficiently.\n")


attendance = {} 

try:
    num_entries = int(input("Enter number of students to record: "))
    for i in range(num_entries):
        print(f"\n--- Entry {i+1} ---")
        while True:
            name = input("Enter student name: ").strip()
            if not name:
                print("Name cannot be empty. Please re-enter.")
                continue
            if name in attendance:
                print("Duplicate entry! This student is already recorded.")
                continue
            break

        while True:
            time = input("Enter check-in time: ").strip()
            if not time:
                print("Timestamp missing. Please re-enter.")
                continue
            break

        attendance[name] = time

except ValueError:
    print("Invalid input! Please enter a valid number for entries.")


print("\nAttendance Summary".center(45, "-"))
print(f"{'Student Name':20s}\t{'Check-in Time'}")
print("-" * 45)

for name, time in attendance.items():
    print(f"{name:20s}\t{time}")

print("-" * 45)
print(f"Total Students Present: {len(attendance)}")


choice = input("\nDo you want to calculate absentees? (yes/no): ").lower()
if choice == "yes":
    try:
        total_students = int(input("Enter total number of students in class: "))
        absentees = total_students - len(attendance)
        if absentees < 0:
            absentees = 0
        print(f"Total Present: {len(attendance)}")
        print(f"Total Absent: {absentees}")
    except ValueError:
        print("Invalid input! Please enter a valid number.")


save_choice = input("\nDo you want to save this attendance record? (yes/no): ").lower()
if save_choice == "yes":
    with open("attendance_log.txt", "w") as file:
        file.write("Attendance Report\n")
        file.write(f"Generated on: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n\n")
        file.write(f"{'Student Name':20s}\t{'Check-in Time'}\n")
        file.write("-" * 45 + "\n")
        for name, time in attendance.items():
            file.write(f"{name:20s}\t{time}\n")
        file.write("-" * 45 + "\n")
        file.write(f"Total Present: {len(attendance)}\n")
        if 'total_students' in locals():
            file.write(f"Total Absent: {absentees}\n")
    print("Attendance successfully saved to 'attendance_log.txt'!")

print("\nThank you for using the Attendance Tracker!\n")