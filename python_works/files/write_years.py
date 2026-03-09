file_path = "C:\\Users\\ADMIN\\Desktop\\Development Journey\\python_works\\files\\years.txt"

fw = open(file_path,"w")

for i in range ( 1890,2026):

    fw.write(str(i)+"\n")