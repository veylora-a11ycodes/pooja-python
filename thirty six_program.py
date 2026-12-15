#date: 15-12-2026

# Ask the user how many subjects they want to enter marks for
total_subjects = int(input("How many subjects do you want to enter marks for? "))

# Create variables to store total marks and count passed subjects
total_marks = 0
passed_subjects = 0

# Use a for loop to get marks for each subject (from 1 to total_subjects)
for i in range(1, total_subjects + 1):
    # Take marks as input from the user for each subject
    marks = float(input(f"Enter marks for Subject {i} (out of 100): "))
    
    # Add the current subject's marks to total_marks
    total_marks += marks
    
    # Check if the student passed or failed in this subject
    if marks >= 33:
        print(f"Subject {i}: Pass")
        passed_subjects += 1
    else:
        print(f"Subject {i}: Fail")

# Calculate the overall percentage after the loop finishes
percentage = (total_marks / (total_subjects * 100)) * 100

# Print the final result and summary
print("\n--- Final Result Summary ---")
print(f"Total Marks: {total_marks} / {total_subjects * 100}")
print(f"Passed Subjects: {passed_subjects} out of {total_subjects}")
print(f"Percentage: {percentage:.2f}%")
