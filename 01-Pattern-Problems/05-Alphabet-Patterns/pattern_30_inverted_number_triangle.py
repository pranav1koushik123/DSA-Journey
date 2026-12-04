#---inverted number triangle with Alphabets--#
n=5
a=65
for i in range(n,0,-1):
    for j in range(i):
        print(chr(a+j),end=" ")
    print()
#---Ouput..
"""
A B C D E
A B C D
A B C
A B
A
"""

#--The upper case A letter ascii value is 65 not 64
#--And the @ ascii value is 64
#--chr()is used to convert the number in to character with ascii values
#--ord() is used to conver the character in to number using the ascii value it return ascii number called value...#
