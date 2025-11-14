def add(x,y):
    return x+y
def subtract(x,y):
    return x-y
def multiply(x,y):
    return x*y
def divide(x,y):
    if y==0:
     return "Error"
     return x/y
while True:
    print("Select Operation:")
    print("1.Add")
    print("2.Subtract")
    print("3.Multiply")
    print("4.Divide")
    print("5.Exit")
    i=int(input("Enter a number (1|2|3|4|5):"))
    if i==5:
        print("Result:Exit Calculator")
        break
    num1=float(input("Enter a first number:"))
    num2=float(input("Enter a second number:"))
    if i == 1:
        print("Result:", add(num1, num2))
    elif i == 2:
        print("Result:", subtract(num1, num2))
    elif i == 3:
        print("Result:", multiply(num1, num2))
    elif i == 4:
        print("Result:", divide(num1, num2))
    else:
        print("Invalid choice. Please try again.")