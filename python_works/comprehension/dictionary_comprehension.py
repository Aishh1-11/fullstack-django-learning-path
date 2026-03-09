"""
dictionary comprehension = easy way to create a dictionary from iterable

syntax:
      variable_name = { key:value iteration condition}

"""

arr = [10,11,12,13,14,15]
#       0  1  2  3  4  5
#   op = {10:10^0 , 11:11^1 , 12:12^3..............}

# num:square pairs

square_dictionary = {num:num ** 2 for num in arr}
print(square_dictionary)


#cube dictionary

cube_dictionary = {num:num ** 3 for num in arr}
print(cube_dictionary)


#power of index

power_of_index = {value:value ** index for index,value in enumerate(arr)}
print(power_of_index)


