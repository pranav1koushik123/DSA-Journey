#--Brute-Force Approach--#
def prime_check(n):
    flag=0
    for i in range(2,n):
        if n%i == 0 :
            flag=1
            break
    if flag :
        return "Not a Prime Number"
    else:
        return "Prime Number"
    
n=int(input("enter the Number to check prime:"))
print(prime_check(n))

#---Time Complexity is 0(n)

#--------------------optimal Approach--------------#
def prime_chcek(n):
    flag=0
    for i in range(2,int(n**(0.5))+1):
        if n%i == 0 :
            flag=1
            break
    if flag:
        return "Not a Prime Number"
    else:
        return "Prime Number"
n=65
print(prime_chcek(n))
#--Time Complexity is O(sqrt(n) )
#----because the the sqrt is a Mathamatical Notation---#


