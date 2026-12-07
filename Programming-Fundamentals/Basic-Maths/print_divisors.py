#--Brute Force Approach---------#
def print_divisors(n):
    for i in range(1,n+1):
        if n%i == 0 :
            print(i)

n=36
print(print_divisors(n))


#--Optimal Approch--------#
def print_divisors(n):
    for i in range(1,int(n**(0.5)+1)):
        if n%i == 0 :
            print(i)
            if i != n //i :
                print(n//i)

n=36
print(print_divisors(n))