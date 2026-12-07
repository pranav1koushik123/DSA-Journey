def product_of_number(n):
    digit=0
    product=1
    while n!=0 :
        digit = n%10
        product *= digit
        n=n//10
    return product
n=int(input("Enter the Numver to get the product.."))
print(product_of_number(n))

#--Time complexity = O(log n)
#--Because n is breaked down like n=n//10