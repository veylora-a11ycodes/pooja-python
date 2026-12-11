#date:11-12-2026

marks1=int(input("enter the number: "))
marks2=int(input("enter the number: "))
marks3=int(input("enter the number: "))
marks4=int(input("enter the number: "))

total_percentage=(marks1 + marks2 + marks3 + marks4)/400*100
if (total_percentage>40):
    print("you are passed")
    print(" congratulations")

else:
    print("you are failed try again next year, and i know you can do it at any cost")    