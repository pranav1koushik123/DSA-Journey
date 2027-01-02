def minimum_bits(start,goal):
    xor = start^goal
    flips=0
    while xor > 0:
        flips += xor&1 #--And opearation with 1 every time 
        xor=xor>>1     #-right shift every Time..
    return flips
start=10
goal=7
print(minimum_bits(start,goal))

#--they are asking how many bits we have to flip to convert the number from start to gaol..
#--if it 0 to 1 if it is 1 to 0 if required only..

#--Solution---#
#-xor operations
#-the xor operation shows the difference clearly like it gives 1 when both bits are different 
#--we can count the number of set bits from the final answer then directly that is the anwer like 3