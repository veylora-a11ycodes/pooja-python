#date: 8-12-2026

# date: 08-12-2026
age=int(input("enter the age: "))
if age<0:
    print("Invalid! Get born first 😂")

elif age<5:
    print("everything is free for you")
    print("0 rupees for you")
elif age<18:
    print("little bit costly")
    print("40 rupees")
elif age>100:
    print("not valid, you are a ghost 👻 and you only want to eat me!!!!! ")


else :
    print("costly for you")
    print("150 rupees")
    
    
    # Taking user inputs
age = int(input("Enter your age: "))
is_student = input("Are you a student? (yes/no): ").lower()

# Using if, elif, and else together
if age < 0 or age > 120:
    print("Invalid age! Please enter a realistic age.")

elif age < 5:
    print("Category: Toddler")
    print("Ticket Price: Free!")

elif age <= 18:
    print("Category: Child / Teenager")
    # Nested if-else inside elif
    if is_student == "yes":
        print("Ticket Price: ₹50 (Student Discount Applied)")
    else:
        print("Ticket Price: ₹100")

elif age <= 60:
    print("Category: Adult")
    # Nested if-else inside elif
    if is_student == "yes":
        print("Ticket Price: ₹150 (College Student Discount Applied)")
    else:
        print("Ticket Price: ₹250 (Regular Price)")

else:
    print("Category: Senior Citizen")
    print("Ticket Price: ₹120 (Senior Citizen Discount Applied)")


    
