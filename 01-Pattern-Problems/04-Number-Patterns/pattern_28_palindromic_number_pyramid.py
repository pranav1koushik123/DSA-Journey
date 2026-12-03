#--Palindromic pyramid--#
n=5
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(i,0,-1):
        print(k,end=" ")
    for s in range(2,i+1):
        print(s,end=" ")
    print()

#--Ouput
"""

        1
      2 1 2
    3 2 1 2 3
  4 3 2 1 2 3 4
5 4 3 2 1 2 3 4 5

"""

#------Once again i have the bad practice 
#-tried to print the numbers in reverse order using i-1 value after the first loop
#-it is called bad practice and i understood the logic that is reversing the loop and using the specific loop variable..
