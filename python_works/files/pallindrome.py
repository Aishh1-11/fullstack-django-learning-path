words = ["hello","hai","madam","neveroddeven","cricket","neveroddoreven","steponnopets"]

file_path = "C:\\Users\\ADMIN\\Desktop\\Development Journey\\python_works\\files\\pallindrome.txt"

fw = open(file_path,"w")

for w in words :

    if w == w[::-1]:

        fw.write(w+"\n")