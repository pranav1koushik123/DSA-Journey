n=5
binary=0
for i in range(1,n+1):
    if i%2==0:
        binary=0
    else:
        binary=1
    for j in range(i):
        print(binary,end=" ")
        if binary == 0 :
            binary=1
        else:
            binary=0
    print()

#--the Problem is thinkable and made me to think about the conditions
#--intially i thought to take two number then understood the logic
#--number are changing like when it 1 it is changing to 0 and when it is 0 changing to 1
#--then found a difference in output\
#--then found a pattern that is 
#--when row is odd take 1 first print
#--when row is even take 0 as first number to print
#--Then also found a mistake in print statement position 
#--i placed it after the condition of second loop
#--Then found mistake and changed to before the condiition in second loop 
#--⭐💫Solved-----👊👌