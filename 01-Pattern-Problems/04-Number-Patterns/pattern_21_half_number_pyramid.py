#---To construct full number pyramid pattern first we should understand the half number pyramid
n=5

for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(1,i+1):
        print(k,end=" ")
    print()