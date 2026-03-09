from json import load

file_path = "C:\\Users\\ADMIN\\Desktop\\Development Journey\\python_works\\json_works\\products_dataset.json"

fr = open(file_path,"r")
products = load(fr)

#list all categories

categories = {p.get("category") for p in products }
# print(categories)


#product with stock > 60 as dictionary with stock amount

stock_60 = {p.get("title"):p.get("stock") for p in products if p.get("stock")>60}
# print(stock_60)


# list of product with rating>4.5

rating_4_5 = [p.get("title") for p in products if p.get("rating")>4.5]
# print(rating_4_5)

#Create a dictionary where the key is the category and the value is a list of product titles in that category.

cat_wise_prdcts ={}
for c in categories:

    cat_wise_prdcts[c]=[]

    for p in products :
        
        if c == p.get("category"):
            cat_wise_prdcts[c].append(p.get("title"))

# print(cat_wise_prdcts)

#most expensive and cheapest

most_exp = 0
most_exp_title =""
cheapest = products[0].get("price")
cheapest_title= products[0].get("title")

for p in products:
    if p.get("price") > most_exp:
        most_exp = p.get("price")
        most_exp_title = p.get("title")
    
    if p.get("price") < cheapest:
        cheapest = p.get("price")
        cheapest_title = p.get("title")

print("cheapest :",cheapest_title,cheapest)
print("most expensive :",most_exp_title,most_exp)


