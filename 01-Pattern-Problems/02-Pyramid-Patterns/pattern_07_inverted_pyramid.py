"""n=5
for i in range(1,n+1):
    for j in range(i-1):
        print(" ",end=" ")
    for k in range(n-i+1):
        print("*",end=" ")
    for s in range(n-i):
        print("*",end=" ")
    print()"""
#---------Here also Instead of using Two seperate loops for printing the starts we can use one Loop--#
n=5
for i in range(1,n+1):
    for j in range(i-1):
        print(" ",end=" ")
    for k in range(2*(n-i)+1):
        print("*",end=" ")
    print()

#-----Both shows same output but deriving logic is important 
#--Always draw the observation table and observe and then form the Logic .
