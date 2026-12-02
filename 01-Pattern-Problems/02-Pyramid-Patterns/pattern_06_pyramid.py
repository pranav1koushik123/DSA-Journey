"""n=5
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(i):
        print("*",end=" ")
    for s in range(i-1):
        print("*",end=" ")
    print()"""

#--------Instead of using Two Loops we can use only one Loop to Print Stars--#
n=5
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(2*i-1):
        print("*",end=" ")
    print()

#--------All about the Logic find it by making observation table..
#----Helps in solving DSA problems---#
