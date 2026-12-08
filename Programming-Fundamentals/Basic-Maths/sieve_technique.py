def sieve(n):
    prime=[1]*(n+1)
    prime[0]=0
    prime[1]=0
    for p in range(2,int(n**0.5)+1):
        if prime[p] == 1 :
            for multiple in range(p*p,n+1,p):
                prime[multiple]=0
    for i in range(2,n+1):
        if prime[i]==1:
            print(i) 

n=30
print(sieve(n))

#--Instrestingly got understood and rembered the logic of tables like every time it increaments it original number 
#--and the p value should start from p*p because the numbers less than p*p are already marked as 0 so no need to check
#--Intially we make prime[0]=0 and prime[1]=0
#--because already the number 0 and 1 are not prime number..--#

#--And at last we print the all the true value which are not marked. 
#--And those numbers are called prime numbers..--#
#----------------------Time complexiyt is : O(n log log n)--
#--Listen to Dojo class.--#
