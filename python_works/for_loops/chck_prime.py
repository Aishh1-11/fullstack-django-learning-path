num = int(input("enter a number:"))
temp = 0

for i in range(2,num//2):
    if num%i == 0:
        temp = 1

if temp == 1:
    print(" not Prime number")
else:
    print("prime number")
