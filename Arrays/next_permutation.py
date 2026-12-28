#----Restest----#
def nextpermutation(nums):
    n=len(nums)
    i=n-2
    while i>=0 and nums[i]>=nums[i+1]:
        i=i-1
    if i>=0:
        j=n-1
        while nums[j]<=nums[i]:
            j=j-1
        temp=nums[i]
        nums[i]=nums[j]
        nums[j]=temp
    left=i+1
    right=n-1
    while left<right:
        temp=nums[left]
        nums[left]=nums[right]
        nums[right]=temp
        left=left+1
        right=right-1
    return nums
nums=[1,2,3,4]
print(nextpermutation(nums))
#--Time complextiy is O(n)
#--Space Complexity is O(1)
#---Found the Logic by finding the patterns in different example..
#---Try differnent examples and find the common pattern..--#