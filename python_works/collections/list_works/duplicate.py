
numbers = [10,20,30,10,10,11,12,20,20,11]

numbers.sort()
duplicate_numbers = list()

for current in range(len(numbers)-1):
    next = current+1
    if(numbers[next] == numbers[current]) and numbers[current] not in duplicate_numbers:
        duplicate_numbers.append(numbers[current])


print(duplicate_numbers)