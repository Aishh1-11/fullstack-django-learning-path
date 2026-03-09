text = "ababc"
ch_count = {}

for ch in text:
    if ch in ch_count:
        ch_count[ch] +=1
    else:
        ch_count[ch] = 1


max_count = 0
key = []



for  k,v in ch_count.items() :

    count = v
    
    if count > max_count:
        max_count = count 
        key=[k]
    elif count == max_count:
        key.append(k)
        
    


    
        

print(key)




