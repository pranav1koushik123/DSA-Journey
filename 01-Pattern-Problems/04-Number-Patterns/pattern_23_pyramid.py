#---Already found the Logic for the twol halves pyrmaid so we build logic for the full pyrmaid..
#--By combining the logic of two Halves pyrmaid..
"""n=5
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(1,i+1):
        print(k,end=" ")
    for s in range(1,i):
        print(i-1,end=" ")
        i=i-1
    print()"""

"""
        1
      1 2 1
    1 2 3 2 1
  1 2 3 4 3 2 1
1 2 3 4 5 4 3 2 1

"""
#---Note:Output is correct but 
#--changing the loop vairable is considered as a bad practice.. in the Invtertviews
"""for s in range(1,i):
        print(i-1,end=" ")
        i=i-1"""
#--in the Above code snippet we changed the value of 'i' that is loop variable
#--modifying it cconsidered as a bad practice in interviews avoid doing it 
#--Build your own logic by thinking..

#---Good Practice code ---#
n=5
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(1,i+1):
        print(k,end=" ")
    for s in range(i-1,0,-1):
        print(s,end=" ")
    print()
"""
No Loop variable is modified just used 
for s in range(i-1,0,-1):
        print(s,end=" ")

in the above the it is executed in reverse like the numbers only means while priniting i value
"""