arr =[3,4,5,6,7,8,9,10]

# create a new list that contain cube of all numbers

cube = [num ** 3 for num in arr]
print(cube)


# create a new list that contain only even numbers

even_nums = [num for num in arr if num % 2 ==0]
print(even_nums)


# odd numbers

odd_nums = [num for num in arr if num % 2 != 0]
print(odd_nums)