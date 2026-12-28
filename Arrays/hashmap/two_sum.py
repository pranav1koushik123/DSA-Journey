#--Brute Force Approach---#
def two_sum(nums,target):
    n=len(nums)
    for i in range(n):
        for j in range(i+1,n):
            summ=nums[i]+nums[j]
            if summ==target:
                return i,j
nums=[2,11,14,7]
target=9
print(two_sum(nums,target))
#--Time Complexity is O(n^2)--#
#--Space Complexity is O(1)--#

#--Better Approach --#
def two_sum(nums,target):
    n=len(nums)
    nums.sort()
    print(nums)
nums=[2,11,14,7]
target=9
print(two_sum(nums,target))
