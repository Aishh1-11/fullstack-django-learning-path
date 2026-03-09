

def is_positive(num):


    result = num > 0
    return result
    

assert is_positive(-8) == False , "Test case 1 failed with -ve number"

assert is_positive(8) == True , "Test case 2 failed with +ve number"

assert is_positive(0) == False , "test case 3 failed with zero"