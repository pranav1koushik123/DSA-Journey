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

#--Optimal Approach---#
def two_sum(nums,target):
    n=len(nums)
    hm={}
    for i in range(n):
        diff=target-nums[i]
        if diff in hm:
            return i,hm[diff]
        else:
            hm[nums[i]]=i

nums=[2,11,14,7]
target=9
print(two_sum(nums,target))
#--Optimal version
#--Time complexity is O(N)---#
#--Space Complexity is O(N)--#