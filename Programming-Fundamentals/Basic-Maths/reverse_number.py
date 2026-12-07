def reverse_number(n):
    reverse=0
    digit=0
    
    while n!=0:
        digit=n%10
        reverse=reverse*10+digit
        n=n//10
    return reverse
n=int(input("enter the Number to Reverse:"))
print(reverse_number(n))
