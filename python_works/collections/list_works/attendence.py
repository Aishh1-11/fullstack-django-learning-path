
attendance = ["H","A","P","O","O","A","H"]
#              0   1   2   3   4   5   6

attendance[4] = "p"

off_count = 0
on_count = 0
hd_count = 0
absent_count = 0

for i in attendance:
    if i == "H":
        hd_count +=1
    elif i == "A" :
        absent_count +=1
    elif i == "P" :
        off_count +=1
    elif i == "O" :
        on_count +=1


print("offline count =",off_count)
print("online count =",on_count)
print("holiday count =",hd_count)
print("absent count =",absent_count)


        


        


