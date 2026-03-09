# i=1
# for row in range(5,1,-1):
#     for col in range(1,6):

#         if row == col:

#             print(i*"*   ",end=" ")

#         else :
#             print(" ",end=" ")
#     print()
#     i=i+1


for row in range(1,6):
    for sp in range(1,6-row):
        print(" ",end="")
    for col in range (1,row+1):
        print("* ",end="")
    print()