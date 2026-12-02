n=5
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(i):
        if k==0:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    for s in range(i-1):
        if s==i-2:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
for a in range(1,n):
    for b in range(a):
        print(" ",end=" ")
    for c in range(n-a):
        if c==0 :
            print("*",end=" ")
        else:
            print(" ",end=" ")
    for d in range(n-a-1):
        if d==n-a-2:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

"""
        *
      *   *
    *       *
  *           *
*               *
  *           *
    *       *
      *   *
        *


"""