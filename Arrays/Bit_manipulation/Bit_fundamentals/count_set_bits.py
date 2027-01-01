def count_set(n):
    count=0
    while n>0:
        if n&1:
            count = count+1
        n=n>>1
    return count
n=int(input("enter the number to count number of set bits."))
print(count_set(n))
#--Here we cut the number by 1 bit at a time we move it towards right 
#--And then we check moved bit with 1 by performing and operation..
#--we put a count variable to count the number of set bits..--#
