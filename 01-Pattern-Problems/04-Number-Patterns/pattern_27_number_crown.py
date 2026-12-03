n=3
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    for k in range(n-i):
        print(" ",end=" ")
    for _ in range(n-i):
        print(" ",end=" ")
    for s in range(1,i+1):
        print(i,end=" ")
        i=i-1
    print()
for a in range(1,n):
    for b in range(1,n-a+1):
        print(b,end=" ")
    for c in range(a):
        print(" ",end=" ")
    for d in range(a):
        print(" ",end=" ")
    for e in range(n-a,0,-1):
        print(e,end=" ")
    print()

#-Output--
"""
1         1
1 2     2 1
1 2 3 3 2 1
1 2     2 1
1         1

"""
#-Always compare the written code outpu with the given output
#--and think properly with patience and build the logic by analysis..

#--AT first i though it is simple just printing the numbers then i observed
#--at right side number are reversed like 2,1 not 1,2 as regular
#--that is why re-return the Logic....--#
