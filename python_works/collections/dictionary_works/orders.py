
orders =["tea","coffee","tea","tea","coffee","coldcoffe","cappuccino","coldcoffe","lemon tea"]

order_count = {}

for o in orders:
    if o in order_count:
        order_count[o] +=1
    else:
        order_count[o] = 1

print(order_count)