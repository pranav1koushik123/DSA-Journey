def happy_number(n):
    digit=0
    result=0
    visited=set()
    while result != 1 :
        if n in visited:
            return "Not a Happy Number.."
        visited.add(n)
        result = 0
        while n!= 0 :
            digit = n%10
            result=result+digit**2
            n=n//10 
        n=result   
    return "Happy Number"
n=19
print(happy_number(n))