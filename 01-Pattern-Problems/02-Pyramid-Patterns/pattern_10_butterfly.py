n=5
for i in range(1,n+1):
    for j in range(i):
        print("*",end=" ")
    for s in range(n-i):
        print(" ",end=" ")
    for h in range(n-i):
        print(" ",end=" ")
    for v in range(i):
        print("*",end=" ")
    print()
for a in range(n,0,-1):
    for b in range(a):
        print("*",end=" ")
    for c in range(n-a):
        print(" ",end=" ")
    for _ in range(n-a):
        print(" ",end=" ")
    for _ in range(a):
        print("*",end=" ")
    print()

#--Output--
"""
*                 *
* *             * *
* * *         * * *
* * * *     * * * *
* * * * * * * * * *
* * * * * * * * * *
* * * *     * * * *
* * *         * * *
* *             * *
*                 *
"""