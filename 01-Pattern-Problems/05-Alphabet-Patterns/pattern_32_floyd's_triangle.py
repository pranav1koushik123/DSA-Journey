n=5
a=65
for i in range(1,n+1):
    for j in range(1,i+1):
        print(chr(a),end=" ")
        a=a+1
    print()
#--Ouput
"""
A
B C
D E F
G H I J
K L M N O

"""

#--Intially got confused but compared with the floyd number triangle and got the logic and applied..
#--always analyze before making the logic and do the dry when it goes wrong definitely we will get the Logic..
