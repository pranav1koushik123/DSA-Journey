def fibbo_number(n):
    a=0
    b=1
    for i in range(n):
        print(a)
        c=a+b
        a=b
        b=c
n=7
print(fibbo_number(n))

#--fIRST try to understand the defination 
#--then write the output on the paper
#--and then find the pattern and assign variable and track it 
#--then you will get the logic.

"""
at first a=0 and b=1 and then c=a+b
a become b and c becomes b 
assignment is done from right to left when it is with vairables
like a=b a value is replace d with the b value..

"""