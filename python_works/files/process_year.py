file_path = "C:\\Users\\ADMIN\\Desktop\\Development Journey\\python_works\\files\\years.txt"

fr = open(file_path,"r")

for y in fr:

    year = int(y.rstrip("\n"))

    if year % 100 == 0 and year %400 == 0 or year % 100 !=0 and year % 4 == 0:
        print(year)
