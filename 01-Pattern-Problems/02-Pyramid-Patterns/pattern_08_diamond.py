n=5
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(2*i-1):
        print("*",end=" ")
    print()
for a in range(1,n):
    for b in range(a):
        print(" ",end=" ")
    for c in range(2*(n-a)-1):
        print("*",end=" ")
    print()

#---Always observe the output and draw the observation table when it goes wrong
#--In the second loop of lower inverted triangle ther are only four rows not five 
#---That is why we subract -1 for every row.. ⭐⭐⭐