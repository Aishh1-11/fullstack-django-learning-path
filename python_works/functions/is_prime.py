def is_prime(n) :

    prime = True
    for i in range (2,int(n**0.5+1)):

        if n % i == 0:
            prime = False
            break
    
    return prime

# print(is_prime(2))


# print prime numbers upto a limit

def upto_limit_prime(n) :

    
    for i in range (1,n):

        if n % i == 0:
          print(i)
    
    
upto_limit_prime(2)

        

    
