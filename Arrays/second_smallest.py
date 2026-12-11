def second_smallest(nums):
    first_smallest=float('inf')
    second_smallest=0
    n=len(nums)
    for i in range(n):
        if nums[i]<first_smallest:
            second_smallest=first_smallest
            first_smallest=nums[i]

        elif first_smallest < nums[i] < second_smallest:
            second_smallest=nums[i]
    return second_smallest
nums = [10, 5, 20, 8, 30]
print(second_smallest(nums))

