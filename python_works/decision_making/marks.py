mark1 = int(input("Enter Mark 1:"))
mark2 = int(input("Enter Mark 2:"))
mark3 = int(input("Enter Mark 3:"))

total_marks = mark1 + mark2 + mark3

if total_marks >=140:
    print("""Excellence pool""")
elif total_marks >= 130:
    print("""Progress pool""")
elif total_marks >= 120:
    print("""Foundation pool""")
else:
    print("""Dead pool""")

