# date: 28-11-26

# 1. TUPLE: Used to store fixed data that cannot be changed (immutable)
weekdays = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday")
print("Office Days:", weekdays)
print("First day of the week:", weekdays[0])

# 2. SET: Used to store unique items and automatically remove duplicates
enrolled_students = ["Rahul", "Priya", "Amit", "Rahul", "Neha", "Priya"]
unique_students = set(enrolled_students)

print("\nOriginal List:", enrolled_students)
print("Unique Students (Set):", unique_students)

# 3. SET OPERATIONS: Union, Intersection, and Difference
python_batch = {"Rahul", "Priya", "Neha"}
java_batch = {"Amit", "Priya", "Karan"}

# Common students in both batches
print("\nStudents in both batches (Intersection):", python_batch.intersection(java_batch))

# All unique students across both batches
print("All students (Union):", python_batch.union(java_batch))

# Students only in the Python batch
print("Only in Python batch (Difference):", python_batch.difference(java_batch))
