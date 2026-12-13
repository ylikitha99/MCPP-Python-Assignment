# Simple Calculator Program
def add(a,b):
    return a+b
def Subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide (a,b):
    return a/b
    if b == 0 :
        return "cannot divide by zero"
    else:
        return a/b
while True:
    print("\n-------- SIMPLE CALCULATOR----------")
    print("1.Addition")
    print("2.Subtract")
    print("3.Multiplication")
    print("4.Division")
    choice=int(input("Enter your choice  :"))
    if choice==5:
        print("Thank you!")
        break
    if choice >=1 and choice <=4:
        num1= float(input("Enter first number  :"))
        num2= float(input("Enter second number :"))
        if choice ==1:
            print("Result:", add(num1,num2))
        elif choice ==2:
            print("Result:", Subtract(num1,num2))
        elif choice ==3:
            print("Result:", multiply(num1,num2))
        elif choice ==4:
            print("Result:", divide(num1,num2))
else:
    print("Invalid choice! Please try again.")
