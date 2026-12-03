#---Second Half pyramid to construct the full pyrmaid number pattern..
n=5
for i in range(1,n):
    for j in range(i):
        print(i,end=" ")
        i=i-1
    print()