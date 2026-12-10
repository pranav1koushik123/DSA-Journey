def automorphc_number(n):
    square = n**2
    while square !=0 and n!= 0 :
        digit = square%10
        digitn = n%10
        if digit == digitn :
            square=square//10
            n=n//10
        else:
            return "Not an Automorphic Number"
    return "Automorphic Number.."

n=7
print(automorphc_number(n))

#=---Intially have not got any idea 
#--but after reading the defination of automorphic number got some idea an build logic..--#
#-took mulitple dry runs to build the correct logic failed for 3 time at first
#--was actuallly done when i put on the paper so must put the logic in to paper first then 
#--dry run and correct it..--#
#--Flow of Program--#
"""
square the given number
and extract the digit from the given value and squared number
until any of the number become zero
intially compare the last digits first if it matches move further and reduce the number
and then do the same for the reduced number
then extract the digits from the reduced number if it matches OK
if it does not matches "Return Automorphic Number.."
"""