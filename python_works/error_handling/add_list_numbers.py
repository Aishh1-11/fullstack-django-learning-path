numbers = [39,4,7,9,23,56,8,0,43,1,22,23]

# read to index position and print division result of numbers at that position

index1 = int(input("Enter index 1 :"))
index2 = int(input('Enter index 2:'))

try:
    elmnt1 = numbers[index1-1]
    elmnt2 = numbers[index2-1]

    try:
        result = elmnt1/elmnt2

    except ZeroDivisionError as ze :
        print(ze)

except IndexError as ie:
    print(ie)
    

finally:
    print("database commit")
    print("program completed")
    




