"""
class dict:
   def keys(self)    #return all keys
   def values(self)  # return all values
   def items(self)   #return key and values
   def pop(self,key) #remove that key value pair
   def get(self,key) #return the value of that key
"""
course = {
    "name":"python Django",
    "duration":"6 month",
    "fee":36000,
    "tutor":"Sajay"

}

all_keys = course.keys()  

for k in all_keys:
    print(k)


all_values = course.values()

for v in all_values:
    print(v)

for k,v in course.items():
    print(k,v)


course.pop("fee")
print(course)

print(course.get("names"))    # invalid key returns none 
#print(course["names"])      # invalid key returns key error
print("Completed")

