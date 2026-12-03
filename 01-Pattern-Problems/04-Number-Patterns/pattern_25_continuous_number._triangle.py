n=5
number=0
for i in range(1,n+1):
    for j in range(i):
        number=number+1
        print(f"{number}",end=" ")
    print()

#---output
"""

1
2 3
4 5 6
7 8 9 10
11 12 13 14 15

"""
#---Always observe the output carefully and build logic 
#--always check the position of update statment and print statement correctly
#---And change appropriately to the output...