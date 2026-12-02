n=5
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(i):
        if k==0 or i==n:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    for s in range(i-1):
        if i==n or s==i-2:
            print("*",end=" ")
        else:
            print(" ",end=" ")

    print()

"""
        *
      *   *
    *       *
  *           *
* * * * * * * * *

"""