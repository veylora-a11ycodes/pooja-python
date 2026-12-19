# date: 19-12-2026

# Store student details and subjects
student_name = input("Enter student name: ")
subjects = ["Math", "Physics", "Chemistry", "English", "Computer Science"]
marks = []

print("\n--- Enter Marks (out of 100) ---")

# Loop through each subject to collect marks
for subject in subjects:
    score = float(input(f"{subject}: "))
    marks.append(score)

# Calculate total and percentage
total_marks = sum(marks)
percentage = (total_marks / (len(subjects) * 100)) * 100

# Determine grade using conditional logic
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

# Print final report card
print("\n==============================")
print(f"REPORT CARD: {student_name.upper()}")
print("==============================")
print(f"Total Marks : {total_marks} / {len(subjects) * 100}")
print(f"Percentage  : {percentage:.2f}%")
print(f"Final Grade : {grade}")
print("==============================")
