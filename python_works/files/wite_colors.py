colors = ["red","blue","green","orange"]

file_path = "C:\\Users\\ADMIN\\Desktop\\Development Journey\\python_works\\files\\colors.txt"

fw=open(file_path,"a")

for c in colors:

    fw.write(c+"\n")
    