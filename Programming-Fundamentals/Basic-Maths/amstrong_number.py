def count_number(n):
    count=0
    while n!= 0 :
        count=count+1
        n=n//10
    return count
    
def amstrong(n):
    value=count_number(n)
    product=0
    f_product=0
    digit=0
    original=n
    while n!=0:
        digit=n%10
        product=digit**value
        f_product=f_product+product
        n=n//10
    if original==f_product:
        return "Amstrong-Number.."
    else:
        return "Not an Amstrong Number.."

n=123
print(amstrong(n))
#---Amstrong Number is a number will be same even its each digit is reaised to exponent of number of digits.. 
#---First understand how we calculate in basic way then create the algo and write the code..
#--first think then write code...--#
