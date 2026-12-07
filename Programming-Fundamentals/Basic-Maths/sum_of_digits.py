def sum_of_digit(n):
    digit=0
    summ=0
    while n!=0:
        digit=n%10
        summ += digit
        n=n//10
    return summ
n=236
print(sum_of_digit(n))
