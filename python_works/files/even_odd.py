file_path_even ="C:\\Users\\ADMIN\\Desktop\\Development Journey\\python_works\\files\\even.txt"

file_path_odd = "C:\\Users\\ADMIN\\Desktop\\Development Journey\\python_works\\files\\odd.txt"

nums = [10,20,22,28,30,33,35,37]

fwe= open(file_path_even,"a")

fwo = open(file_path_odd,"a")

for num in nums :

    if num % 2 == 0:

        fwe.write(str(num)+"\n")

    else:

        fwo.write(str(num)+"\n")


