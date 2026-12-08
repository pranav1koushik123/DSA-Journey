"""def perfect_number(n):
    summ=0
    for i in range(1,n+1):
        if n%i == 0 :
            summ += i
    summ = summ - n
    if summ==n :
        return "perfect_Number"
    else:
        return "Not a perfect_Number"


n=28
print(perfect_number(n))"""
#---Time complexity is O(n)
#---Space Complexity is O(1)

#---Optimal Approach---#
def perfect_number(n):
    if n<=1 :
       return "Not a Perfect Number"
    summ=1
    for i in range(2,int(n**(0.5))+1):
        if n%i == 0 :
            summ=summ+i
            if i != n//i :
                summ = summ+n//i
    if summ == n :
        return "perfect_Number"
    else:
        return "Not a Perfect Number"
n=28
print(perfect_number(n))

