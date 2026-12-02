n=5
for i in range(n):
    for j in range(n):
        if i==0 or j==0 or i==n-1 or j==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

#---Always try to think in simple and logical way don't make it too complex..
#--Always practice basic fundamental problem before solving the big problmes
#---Everything has to be learned first before solving...