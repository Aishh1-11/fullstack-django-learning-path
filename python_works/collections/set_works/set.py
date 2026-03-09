#set
#define
#unorderd (Index ot supported)
#duplicates not allowed all items are unique
#methods


st={10,"hai",10,"hai","melna"}

print(st)




"""
str:
 union:
 intersection():
 difference():
 issuperset():
 issubset():
 add(self,object) : add an object
 update(): update a set with another set

"""


st1={10,20,30,40}
st2={100,10,200,20,300,30}


print(st1.issuperset(st2))
print(st1.issubset(st2))
print(st2.issuperset(st1))

union_set = st1.union(st2)

print(union_set)

intersection_set = st1.intersection(st2)
print(intersection_set)

difference_set = st1.difference(st2)
print(difference_set)