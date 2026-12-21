#-----better Approach can be Optimized----#
def maximum_subarray(nums):
    n=len(nums)
    summ=0
    maxi=float('-inf')
    for i in range(n):
        summ += nums[i]
        if summ > maxi:
            maxi = summ
        if summ < 0:
            summ =0
    return maxi
nums = [-2,1,-3,4,-1,2,1,-5,4]
print(maximum_subarray(nums))

#--Time Complexity is O(n)---#
#--Space complexity is O(1)--#