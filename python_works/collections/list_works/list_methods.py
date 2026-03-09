"""
class list:

     def append(self,object):                #### append object to the end of the list
     def insert(self,index,object)           #### add object to specified index   #### For invalid index , element added to las index
     def pop(self,index=-1)                  #### Remove and return item at specified index    ### error for invalid index
     def index(self,object)                  #### Return first index of he value
     def count(self,object)                  #### Return the occurence of item
     def copy()                              #### Return shallow vopy of the object   | deepcopy
     def sort(self,reverse = Trur)                  #### 
     def clear()
     def extended()                          #### Extend one list with another list
     def remove( object)                            #### Remove first occurence of object


       
 """


colors = ["Red","Green","Blue"]
print(colors)

colors.append("Black")
print(colors)


"""
INSERT
"""
colors.insert(2,"yellow")
print(colors)
colors.insert(-1,"pink")
print(colors)
colors.insert(20,"Purple")
print(colors)
colors.insert(-20,"grey")
print(colors)



"""
POP
"""

colors.pop(-1)
print(colors)

"""
INDEX
"""
print(colors.index("Green"))


"""
COUNT
"""

print(colors.count("Green"))

#############################################################################################


colors_cpy = colors       #### here when we use = two variables points to same memory locations, so when we edit colors... colors_spy will also be subjected to the same editing
print(colors_cpy)


############################################################


colors_cpy=colors.copy()
print(colors_cpy)                         ## here a new memory location is assigned and the value value is copied to that memory location





numbers = [1,2,3,[5,4,7,6]]
num_cpy = numbers.copy()
print(numbers)
print(num_cpy)

num_cpy[3][1] =10
print(numbers)                         ##### here both will get edited 
print(num_cpy)


####************************************************************************


""" 
SORT

"""

expenses = [1000,2000,3000,4000,5000,1500]

expenses.sort(reverse=True)
print(expenses)


expenses.clear()
print(expenses)



###############################33333


"""
EXTEND
"""

arr1 = [1,2,3,4,5]
arr2 = [45,56,23,54]

arr2.extend(arr1)                     # elements of arr1 + elements of arr2
print(arr1)
print(arr2)                      

##########################################


""" 
 REMOVE
 """

arr2.remove(54)
print(arr1)








