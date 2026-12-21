def moveZeroes(nums):
    n=len(nums)
    j=0
    for i in range(n):
        if nums[j] != 0 :
            temp=nums[i]
            nums[i]=nums[j]
            nums[j]=temp
    return nums
nums = [0,1,0,3,12]
print(moveZeroes(nums))
#---Time complexity is O(n)--Because we are traversing the entire array in worstcase..
#--we replace the zero element with the non zero element and we keep the non zero element one by one not randomly..
#--Solved it many times..
