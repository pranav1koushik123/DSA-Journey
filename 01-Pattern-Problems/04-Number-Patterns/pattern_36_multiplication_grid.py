n=5
result=1
for i in range(1,n+1):
    number=i
    result=i
    for j in range(1,n+1):
        result=number*j
        print(result,end=" ")
    print()

#---Output
"""

1 2 3 4 5
2 4 6 8 10
3 6 9 12 15
4 8 12 16 20
5 10 15 20 25

"""
#---took me more time to build logic
#--But found logic with taking help of gpt..
#--Made me to think..
#---found the Logic only through analysis by different implementations..
#--Position of "result=number*j" matters a lot in printing.. keeping it after print statements makes huge difference..
#  