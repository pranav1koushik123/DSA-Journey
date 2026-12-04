n=4
a=n*(n+1)//2
for i in range(n,0,-1):
    for j in range(i):
        print(a,end=" ")
        a=a-1
    print()

#--Observe the Output carefully 
#--the numbers are decreasing by -1 and the number is starting from 10
#--why 10 ?? first row 4 elements second row 3 elements+ thir row 2 elements + fourth row 1 elemnts
#====total sum is 4+3+2+1=10 that is why starting from 10..

