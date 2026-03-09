def is_armstrng(n):
    temp = n
    armstrng = 0
    j = len(str(n))

    while n>0:
        i = n % 10
        armstrng = armstrng + i**j
        n = n // 10


    return True if temp == armstrng else False 
