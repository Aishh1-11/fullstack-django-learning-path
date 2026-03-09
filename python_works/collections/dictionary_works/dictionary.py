
# dictionary key:value
#Searching mechanism is faster in dictionry

attendance = {"monday":"O","tuesday":"O","wednesday":"A"}

print(attendance["tuesday"])

laptop = {"brand":"acer","model":"Aspire Lite","color":"Grey","price":35000}

print(laptop["brand"])
print(laptop["price"])

if "color" in laptop:
    print("Exist")
else:
    print("Not exist")

laptop["os"] = "Ms windows 11"
laptop["processor"] = "Intel coe i3"

print(laptop)