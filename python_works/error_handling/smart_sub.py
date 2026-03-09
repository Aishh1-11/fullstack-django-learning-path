

def smart_sub(n1,n2):

    return abs(n1-n2)


assert smart_sub(8,2) == 6 , "test case 1 failed with n1 > n2"

assert smart_sub(2,8) == 6 , "test case 2 failed with n1 < n2"

assert smart_sub(50,40) == 10 , "test case 3 failed"