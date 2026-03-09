
"""
lambda function :  Anonymous function with single expression

syntax :
       
       reference_name = lambda p1,p2,p3,.....pn : expression 


       normal functions for adding 2 numbers

       def add(n1,n2):
           
           return n1 + n2

      add = lambda n1,n2 : n1 + n2

      sub = lambda n1,n2 : n1 - n2

      cube = lambda n1 : n1 ** 3
       

"""


add = lambda n1,n2 : n1 + n2

print(add(10,20))

sub = lambda n1,n2 : n1 - n2
print(sub(20,10))

cube = lambda n1 : n1 ** 3
print(cube(10))

#create a lambda function with 2 parameter n1,n2 return maximum number and

max2 = lambda n1,n2 : n1 if n1 > n2 else n2   # return n1 if n1 > n2 else return n2
print(max2(30,20))

min2 = lambda n1,n2 : n1 if n1 < n2 else n2    # return n1 if n1 < n2 else n2
print(min2(30,50))

# create a lambda function with one parameter n return true if n is even else return false

is_even = lambda n : True if n % 2 == 0 else False
print(is_even(10))


is_odd = lambda n : n % 2 != 0
print(is_odd(7))

is_negative = lambda n : n < 0
print(is_negative(54))

is_positive = lambda n : n>0
print(is_positive(-8))