items=[
   {"id":1,"code":"uda","name":"uzhunuvada","price":15},
   {"id":2,"code":"pda","name":"parippuvada","price":15},
   {"id":3,"code":"bfry","name":"bananafry","price":18},
   {"id":4,"code":"sma","name":"samoosa","price":15},
   {"id":5,"code":"cbn","name":"creambun","price":20},
   {"id":6,"code":"tea","name":"tea","price":12},
   {"id":7,"code":"cfe","name":"coffe","price":20},
   {"id":8,"code":"lme","name":"limejuice","price":20},

]

order_items=[]

while(True):

    item_code = input("Enter item code :")

    qty = int(input("Enter item quantity:"))

    item = [it for it in items if it.get("code")== item_code][0]

    order_item = { "name": item.get("name"),"qty" : qty, "total" : item.get("price")*qty}
    
    print(item)

    order_items.append(order_item)

    response = input("Do you want to continue press y for yes : n for n:")

    if response == "n":
        break

print("Orderd items :",order_items)


file_path = "C:\\Users\\ADMIN\\Desktop\\Development Journey\\python_works\\pos-billing-app\\bill.txt"

fw = open(file_path,"w")
fw.write("name \t qty \t price \t \n")


for order in order_items:

    fw.write(order.get("name") + "\t" + str(order.get("qty")) + "\t" + str( order.get("total"))+ "\n")