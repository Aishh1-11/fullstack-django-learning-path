"""  list comprehension is an easy way to create a list from an iterable
     
syntax:
    variable = return_value iteration condition

"""

arr =[10,11,12,13,14,30,50]


# squares
squares = [num ** 2 for num in arr]
print(squares)


#cubes
cubes = [num **3 for num in arr]
print(cubes)

#numbers greater than 25
num_gt_25 = [num for num in arr if num > 25]
print(num_gt_25)


#num added 5
num_added_5 =[num + 5 for num in arr]
print(num_added_5)