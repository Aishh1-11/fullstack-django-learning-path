file_path = "C:\\Users\\ADMIN\\Desktop\\Development Journey\\python_works\\files\\data.txt"

word_count = {}

fr = open(file_path,"r")

for line in fr:

    line = line.rstrip()

    words = line.lower().split(" ")

 

    word_count = {w:words.count(w) for w in words}

    print(word_count)


    