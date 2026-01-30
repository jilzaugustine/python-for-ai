"""Write four functions: add, subtract, multiply, divide.
Then write a main function that asks the user which operation they want"""

def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def division(a,b):
    if (b==0):
        return "error"
    else:
        return a/b

num1=float(input("enter 1st number"))
num2=float(input("enter second number"))

def calculator(num1,num2):
    print("enter operation")
    print("1.addition")
    print("2.subtraction")
    print("3.multiplication")
    print("4.Division")
    choice=int(input("enter your choice(1/2/3/4)"))
    if choice == 1:
        print("Result:", add(num1, num2))
    elif choice == 2:
        print("Result:", subtract(num1, num2))
    elif choice == 3:
        print("Result:", multiply(num1, num2))
    elif choice == 4:
        print("Result:", division(num1, num2))
    else:
        print("Invalid choice!")
calculator(num1,num2)
