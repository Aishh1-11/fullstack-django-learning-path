
from json import load

filepath ="C:\\Users\\ADMIN\\Desktop\\Development Journey\\python_works\\json_works\\student.json"

fr = open(filepath,"r")

students = load(fr)

for std in students:

    print(std.get("name"))

all_departments = { std.get("department") for std in students}

print(all_departments)


