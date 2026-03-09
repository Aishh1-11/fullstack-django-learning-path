
# largest among 3

num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))
num3 = int(input("Enter third number:"))

if num1> num2 and num1>num3:
    print("Greatest number:",num1)

elif num2>num3 and num2>num1:
    print("Greatest number:",num2)

elif num3>num1 and num3>num1:
    print("Greatest number:",num3)

elif num3 == num1 == num2:
    print("all numbers are equal")
    

