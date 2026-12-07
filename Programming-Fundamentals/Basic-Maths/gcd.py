#---Brute Force Approach--#
"""def gcd(a,b):
    mini=min(a,b)
    for i in range(mini,0,-1):
        if a%i == 0 and b%i == 0:
            return i
    
a=18
b=12
print(gcd(a,b))"""
#---we are doing it till only minimum number because the factors cannot more than the minimum number by mathamatically..--#
#--@we are checking the factors in reverse order  because we need the greater number not smaller one...--#
#--and when we get the number which divides both the number we just return it..
#--that number is called the Gcd number
#--Time complexity is O(min(a,b))
#--Space Complexit=ty is O(1) constant Space..

#--Note:
#--First understand What is GCD and the common way to do it..
#--Then make algorithm and write code..--#

#---Optimal Approach--------#
def gcd(a,b):
    result=0
    while a>=1 and b>=1:
        if a>b:
            result=a%b
            a=result
        else:
            result=b%a
            b=result
    if a==0:
        return b
    else:
        return a
        
a=int(input("enter a value:"))
b=int(input("enter b value:"))
print(gcd(a,b))

#--Notes:-
#--This is the optimal Approach..
#--here we always divide the larger number with smaller number..
#--