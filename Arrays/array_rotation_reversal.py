#--Right Rotation of an array..--#
#--Brute Force Approach--#
def right_rotation(nums,k):
    n=len(nums)
    a=[]
    for i in range(n-k,n):
        a.append(nums[i])
    for j in range(n-k-1,-1,-1):
        nums[j+k]=nums[j]
    for z in range(k):
        nums[z]=a[z]
    return nums
nums = [-1,-100,3,99]
k=2
print(right_rotation(nums,k))

#---Time complexity is O(n)--#
#---Space Complexity is O(K) where is k is the number of elements to be rotated--#
#--Here we are taking extra space to store the elements which has to be rotated..--#

#--Better Approach ---#
def right_rotation(nums,k):
    n=len(nums)
    a=[]
    if n>k:
        k=k%n
    for i in range(n-k,n):
        a.append(nums[i])
    for j in range(n-k-1,-1,-1):
        nums[j+k]=nums[j]
    for z in range(k):
        nums[z]=a[z]
    return nums
nums=[-1,-100,3,99]
print(right_rotation(nums,k))
#---Time complexity is same as 0(n) but reduce the number of rotation when number of ration are greateer thatn k value..
#--Space complexity is same as O(k) because we are using the same extra space to store the elements that to be rotated..


#--Optimal Approach ---#
def right_rotation(nums,k):
    n=len(nums)
    if k>n:
        k=k%n
    i=n-k
    j=n-1
    while i<j:
        temp=nums[i]
        nums[i]=nums[j]
        nums[j]=temp
        i=i+1
        j=j-1
    i=0
    j=k
    while i<j:
        temp=nums[i]
        nums[i]=nums[j]
        nums[j]=temp
        i=i+1
        j=j-1
    i=0
    j=n-1
    while i<j:
        temp=nums[i]
        nums[i]=nums[j]
        nums[j]=temp
        i=i+1
        j=j-1
    return nums
nums=[1,2,3,4,5,6,7]
k=3
print(right_rotation(nums,k))
#--Time complexity is O(n)
#--Space complexity is reduce to O(1) becuse we have not used any extra space here..--#
#------------This is most optimal answer for this becuase to rotated we must visit all the elements we cannot roatte with out visisting each one..--#
