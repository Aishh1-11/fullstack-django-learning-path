# read numbers from numbers.txt
#find max number
#find min number


# write all those numbers to result.txt

file_input_path = "C:\\Users\\ADMIN\\Desktop\\Development Journey\\python_works\\error_handling\\numbers.txt"
file_output_path = "C:\\Users\\ADMIN\\Desktop\\Development Journey\\python_works\\error_handling\\result.txt"

numbers=[]


try:
   
   fr = open(file_input_path,"r")
   fw = open(file_output_path,"w")

   for line in fr :
      
      num=int(line.rstrip("\n"))
      numbers.append(num)

   max_number = max(numbers)
   min_number = min(numbers)
   total = sum(numbers)

   fw.write("maximum number ="+str(max_number)+"\n")
   fw.write("minimum number = "+str(min_number)+"\n")
   fw.write("sum of numbers = "+str(total)+"\n")

except FileNotFoundError as e:
   
   print(e)

finally:
   fr.close()
   fw.close()


      