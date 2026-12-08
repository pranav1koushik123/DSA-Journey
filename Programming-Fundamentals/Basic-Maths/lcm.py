#--Brute Force approach.--#
def lcm(a,b):
    start=max(a,b)

    while True:
        if start%a == 0 and start%b == 0 :
            return start
        start +=1
a=4
b=6
print(lcm(a,b))
#-----LCM(a,b)>=max(a,b)
#--Brute force approach takes lot of time for the large number like 345 and 467 like that..
#---SO we try to Optimize it..--#

#---Optimized approach---#
def gcd(a,b):
    result=0
    while a>=1 and b>=1 :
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
def lcm(a,b):

    lcm=(a//gcd(a,b))*b
    return lcm
a=12
b=18
print(lcm(a,b))

#---HERE we have used the mathamatical relationship b/w the GCD amd LCM
#--must explore the proof before getting the formula..
