def power_of_2(n):
    if n<=0 :
        return False
    return (n&(n-1)) == 0
n=int(input("enter the number to check the umber of tow or not."))
print(power_of_2(n))

#--Under stood through patter recognition--3
#--when we do the binary fromat form n-1 vale 
#-only set bit is becoming 0 and all other bits are 1-#
#-and when we do the and operation we get the number as 0 then that number is said to be power of 2..(True)
#--🔥Crazy learning--#