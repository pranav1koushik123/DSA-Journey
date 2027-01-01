#-set the right most bit to 1 and then return the number--#
def right_most(n):
    if n == 0:
        return 0
    changed= n | 1 
    return changed
n=10
print(right_most(n))
#--10 -- 1010
#--1 ----0001(OR)
#--------------------
#        1011 ==>11
#--------------------
#output is : 11
#--when we do or operation with 0 | 1=>1 and 1|1=>1
