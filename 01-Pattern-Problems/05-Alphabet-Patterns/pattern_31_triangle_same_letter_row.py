n=5
a=64
for i in range(1,n+1):
    for j in range(i):
        print(chr(a+i),end=" ")
    print()