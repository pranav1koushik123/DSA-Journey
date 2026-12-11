def second_largest(nums):
    n=len(nums)
    largest=0
    s_largest=0
    for i in range(n):
        if nums[i] > largest :
            s_largest=largest
            largest=nums[i]
    return s_largest
nums=[10,20,30,60,5,2,100]
print(second_largest(nums))