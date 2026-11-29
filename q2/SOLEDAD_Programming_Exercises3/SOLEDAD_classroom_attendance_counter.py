print(" === Classroom Attendance Counter ===")
attendance = ["Present", "Absent", "Present", "Present", "Absent", "Present"]

print(f"Student 1: {attendance[0]}")
print(f"Student 2: {attendance[1]}")
print(f"Student 3: {attendance[2]}")
print(f"Student 4: {attendance[3]}")
print(f"Student 5: {attendance[4]}")
print(f"Student 6: {attendance[5]}")

print("\n=== Attendance Summary ===")
print("Total number of students: ", len(attendance))
print("Number of students present: ", attendance.count("Present"))
print("Number of students absent: ", attendance.count("Absent"))

# The program prints a header to show that it is an attendance counter, 
# then displays each student’s status by accessing items in the attendance list, 
# and finally calculates totals using len() and .count() to summarize how many students are present or absent.
