#date: 29-11-2026

# 1. Create a tuple (of student marks)
marks = (85, 92, 78, 90, 88, 92)

# Print the entire tuple
print("All marks:", marks, "!!!")

# 2. Indexing and Slicing (Accessing specific items)
print("First mark is:", marks[0], "!!!")
print("Last mark is:", marks[-1], "!!!")
print("Middle marks (index 1 to 4):", marks[1:4], "!!!")

# 3. Check tuple length and count
print("Total students:", len(marks), "!!!")
print("How many times 92 appears:", marks.count(92), "!!!")

# 4. Print each mark using a loop
print("\n--- List of All Marks ---")
for m in marks:
    print("Student mark is:", m, "!!!")

# 5. Check if an item exists in the tuple 😁
if 90 in marks:
    print("\nYes, 90 is present in the list !!!")
