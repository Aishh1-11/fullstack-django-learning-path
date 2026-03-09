
text = "abcbcdbcd"

#write a program to display character count

ch_count={}

for ch in text :

    if ch in ch_count:
        ch_count[ch] +=1

    else:

        ch_count[ch] = 1

print(ch_count)

#print whose character count more than 1

for k,v in ch_count.items():
    if v>1:
        print(k,v)
#print whose character count equal to 1
for k,v in ch_count.items():
    if v==1:
        print(k,v)

#dictionary methods

"""
def keys(self)
def values(self)
def items(self)
def get(self,key)
def pop(self,key)
def update(self)
"""

""" 
text = "ababc"

write a program to display first recursive character
write a program to display most recursive character


"""