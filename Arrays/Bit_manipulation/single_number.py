"""Given a non-empty array of integers nums, every element 
appears twice except for one. Find that single one.
You must implement a solution with a linear runtime 
complexity and use only constant extra space."""
def single_number(nums):
    n=len(nums)
    xor=0
    for i in range(n):
        xor ^= nums[i]
    return xor
nums = [2,2,1]
print(single_number(nums))
