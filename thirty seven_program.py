# Part 1: Using a 'for' loop
# A 'for' loop is best when you know how many times you want to repeat something.

print("--- Counting with a FOR loop ---")

# range(1, 6) generates numbers from 1 to 5
for number in range(1, 6):
    # Print the current number
    print("For loop count:", number)


# Part 2: Using a 'while' loop
# A 'while' loop repeats as long as a specific condition remains True.

print("\n--- Counting with a WHILE loop ---")

# Create a starting variable
count = 1

# Keep running the loop while 'count' is less than or equal to 5
while count <= 5:
    # Print the current value of count
    print("While loop count:", count)
    
    # Increase count by 1 each time (otherwise, it will loop forever!)
    count = count + 1

print("\nBoth loops are finished!")
