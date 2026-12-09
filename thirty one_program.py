#date: 09-12-2026 

# Student Eligibility Checker
# Created by Pooja

print("================================")
print("     STUDENT ELIGIBILITY CHECKER")
print("================================")

# Get student information
name = input("Enter your name: ")
age = int(input("Enter your age: "))
marks = float(input("Enter your marks (0-100): "))

print("\n---------- STUDENT REPORT ----------")

# Display student information
print("Student Name:", name)
print("Student Age:", age)
print("Student Marks:", marks)

# Check age eligibility
if age >= 18:
    print("Age Status: Eligible")

else:
    print("Age Status: Not Eligible")

# Check academic performance
if marks >= 90:
    print("Performance: Excellent")

elif marks >= 75:
    print("Performance: Very Good")

elif marks >= 50:
    print("Performance: Good")

elif marks >= 0:
    print("Performance: Needs Improvement")

else:
    print("Invalid Marks")

# Final result
if age >= 18 and marks >= 50 and marks <= 100:
    print("\nFinal Result: Eligible for Admission")

else:
    print("\nFinal Result: Not Eligible for Admission")

print("================================")
print("       THANK YOU!^_~")
print("================================")
