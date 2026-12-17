#date: 17-12-2026

# Create an empty list to store tasks
tasks = []

# Use a while loop to keep asking for tasks until the user types 'done'
while True:
    task = input("Enter a task (or type 'done' to finish): ")
    
    # Stop the while loop if the user types 'done'
    if task.lower() == "done":
        break
    
    # Add the entered task to the list
    tasks.append(task)

print("\nYour Task List:")

# Use a for loop to go through each item in the list and display it
for index in range(len(tasks)):
    print(f"{index + 1}. {tasks[index]}")
