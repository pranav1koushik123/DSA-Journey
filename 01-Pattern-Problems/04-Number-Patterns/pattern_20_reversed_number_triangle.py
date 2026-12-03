#-Reversed number Triangle pattern
n=5
for i in range(1,n+1):
    number=5
    for j in range(i):
        print(f"{number}",end=" ")
        number -= 1
    print()

#---Output
"""
5
5 4
5 4 3
5 4 3 2
5 4 3 2 1

"""