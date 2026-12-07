def check_palindrome(n):
    digit=0
    original=n
    reversed=0
    while n!=0 :
        digit=n%10
        reversed=reversed*10+digit
        n=n//10
    if reversed == original:
        return "Palindrome Number"
    else:
        return "Not a Palindrome Number"
n=int(input("enter the Number to check:"))
print(check_palindrome(n))