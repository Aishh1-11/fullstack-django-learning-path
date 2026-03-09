numbers = [2,3,4,5,8,34,56]

index = int(input("Enter the index position:"))

try:
    print(numbers[index-1])

except Exception as e:
    print(e)


print("writing to file")

print("database commit")