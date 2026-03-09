
product = {
    "code": 87566,
    "title":"iron box",
    "category" :"Electronics",
    "Price":2500,
    "brand": "nolta"
}


if "stock" in product:
    print("Stock exist")
else:
    product["stock"] = 50


print(product)


if "offer" in product:
    product["offer"] += 300
else:
    product["offer"] = 250


print(product)


