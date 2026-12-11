def maxi_ones(nums):
    n=len(nums)
    count=0
    maxi=0
    for i in range(n):
        if nums[i] ==  1:
            count=count+1
        else:
            count = 0 
        if count > maxi :
            maxi=count
    return maxi
nums=[1,1,1,1,1,0,0,0,1,1,0,1,1,1,1,0,0,1,0,0,0,1]
print(maxi_ones(nums))
#---Time complexity is O(1)