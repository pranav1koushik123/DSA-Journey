#--Sort number with out using any sorting tecnique..--#
#--array contains only 0,1,2 number sort then in ascending order..
#--keep the number count same..--#

#--Brute Force Approach---#
"""def sort_numbers(nums):
    a=0
    b=0
    c=0
    nums1=[]
    n=len(nums)
    for i in range(n):
        if nums[i]==0:
            a = a+1
        elif nums[i]==1 :
            b += 1
        else:
            c += 1
    for j in range(a):
        nums1.append(0)
    for k in range(b):
        nums1.append(1)
    for s in range(c):
        nums1.append(2)
    return nums1
        
nums=[0,1,0,2,2,1,0,0,0]
print(sort_numbers(nums))"""

#--Time complexity is O(n+n+n+n)=O(4n)=O(n)
#--Space Complexity is O(n) extra space due to new list..

#---better approach -----------#
"""
def sort_numbers(nums):
    a=0
    b=0
    c=0

    n=len(nums)
    for i in range(n):
        if nums[i]==0:
            a = a+1
        elif nums[i]==1 :
            b += 1
        else:
            c += 1
    index=0
    for j in range(a):
        nums[index]=0
        index=index+1
    for k in range(b):
        nums[index]=1
        index=index+1
    for s in range(c):
        nums[index]=2
        index=index+1
    return nums
        
nums=[0,1,0,2,2,1,0,0,0]
print(sort_numbers(nums))"""
#---Time complexity is O(n)---#
#---Space Complexity is O(1) -- have not used the List..--#

#----Optimal Appproach..---#
#--Dutch National Flag Algorithm------------#
