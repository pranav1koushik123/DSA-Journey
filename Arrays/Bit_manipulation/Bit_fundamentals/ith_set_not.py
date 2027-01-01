"""Check if the i-th bit is Set or Not"""
def set_bit(n,i):
    mask =  1<<i
    if n&mask:
        return True
    else:
        return False
n=int(input("enter the Number to check set bit or not : "))
i=0
print(set_bit(n,i))
#--Time complexity is O(1)
#-Space complexity is O(1) NO EXTRA SPACE..--#

#--We create the mask for the ith bit
#-we take 1 number 0 position bit to the i th position with left shift operation
#--Then we perform the And operation to check set bit or not (if both 1 Then True or else False..)
