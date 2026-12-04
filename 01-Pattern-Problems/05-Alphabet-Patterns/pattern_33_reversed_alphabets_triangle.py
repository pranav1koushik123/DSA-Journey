n=5
a=64
for i in range(n,0,-1):
    a=a+i
    for j in range(i):
        print(chr(a),end=" ")
        a=a-1
    print()
#--Ouptput..
"""
E D C B A
D C B A
C B A
B A
A

"""

#--Always observe the output carefully and anlayze it perfectly to perform the Logic..
#--and make modification after a quick dry run if the out doesnot matches..
