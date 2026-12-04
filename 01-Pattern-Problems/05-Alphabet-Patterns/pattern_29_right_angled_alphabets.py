n=5
a=65
for i in range(1,n+1):
    for j in range(i):
        print(chr(a+j),end=" ")
    print()
#--Ouput
"""
A
A B
A B C
A B C D
A B C D E

"""

#-Always observed the output carefully and try to match with previously known patterns
#-and know the inbuilt functions first instead of feeling trouble..
#--get the logic by analysis not with copy..
