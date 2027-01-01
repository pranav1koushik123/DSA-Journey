#--Swap two numbers with out using any temporary vairable..---#
#--Airthmetic operations like addition and subratction and etc..--#
def swapi(a,b):
    c=a+b
    b=c-b
    a=c-a
    return a,b
a=50
b=40
print(swapi(a,b))
#--got pattern through multiple examples and implementation on paper
#-Time complexity is O(1)
#-Space complexity is O(1)

#--⭐⭐very important refer properly..--#
#--Bit manipulation--#
#--Xor operations helps use to replace the values--#
def swapi(a,b):
    a=a^b
    b=a^b
    a=a^b
    return a,b
a=10
b=20
print(swapi(a,b))
#--xor of a^0=>a
#--xor of a^a=>0
#--xor of 