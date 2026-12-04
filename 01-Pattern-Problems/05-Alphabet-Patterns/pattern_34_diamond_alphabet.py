n=5
a=65
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(i):
        print(chr(a+k),end=" ")
    for s in range(i-1,0,-1):
        print(chr(a+s-1),end=" ")
    print()
for m in range(1,n):
    for b in range(m):
        print(" ",end=" ")
    for c in range(n-m):
        print(chr(a+c),end=" ")
    for d in range(n-m-1,0,-1):
        print(chr(a+d-1),end=" ")
    print()
     
#---Output
"""
        A
      A B A
    A B C B A
  A B C D C B A
A B C D E D C B A
  A B C D C B A
    A B C B A
      A B A
        A

"""
#---observer that at the second part of that diamond the characters are goind in reverse order and make sure that logic works well 
#--And always check that your code is have good practice or not ..
#---Never do the bad practice it may effect your logical thinking..
#--do the Analysis of output carefully...--#



