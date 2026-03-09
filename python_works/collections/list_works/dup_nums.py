
numbers = [10,20,30,10,10,11,12,20,20,11]

duplicate_numbers = list()

for num in numbers:

    freq = numbers.count(num)

    if freq>1 and num not in duplicate_numbers:

        duplicate_numbers.append(num)

print(duplicate_numbers)