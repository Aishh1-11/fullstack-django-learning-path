items = ["apple","avacado","beetroot","brinjal","carrot","cucumber"]

# {a:["apple","avocado"],"b":["beetroot","brinjal"],"c":["carrot","cucumber"]}

item_dict = {}

for i in items:
    first_char = i[0]

    if first_char  not in item_dict:

        item_dict[first_char] =[i]

    else :

        item_dict[first_char].append(i)

print(item_dict)

