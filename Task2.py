#TASK 2 - CALCULATOR
#Input Two Number from user-
a=int(input("Enter the First Number:"))
b=int(input("Enter the Second Number:"))

print("Choose operation")
print("+ : Addition")
print("- : Subtraction")
print("* : Multiplication")
print("/ : Division")

#Perform Calculation-
choice=input("Enter your choice:")
if choice=="+":
    print(f"Addition of {a} and {b} is {a+b}")
elif choice=="-":
    print(f"Subtraction of {a} and {b} is {a-b}")
elif choice=="*":
    print(f"Multiplication of {a} and {b} is {a*b}")
elif choice=="/":
    print(f"Division of {a} and {b} is {a/b}")
else:
    print("Invalid choice")
    