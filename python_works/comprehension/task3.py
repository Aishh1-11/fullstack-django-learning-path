arr = [10,11,12,13,14,15,16,17]
# op = {10:even 11:odd 12:even............}


odd_even = {num:"odd" if num % 2 !=0 else "even" for num in arr}

print(odd_even)