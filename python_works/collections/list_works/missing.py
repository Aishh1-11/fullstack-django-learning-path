numbers = [1,2,3,5]

numbers.sort()
flag = 0

for i in range(len(numbers)-1):
    current_element = numbers[i]
    next_element = numbers[i+1]

    diff = next_element - current_element

    if diff != 1:
        print("The least possible positive number is",current_element+1)
        flag = 1
        break
  
if flag == 0:
    print("The least possible positive number is",next_element+1)
