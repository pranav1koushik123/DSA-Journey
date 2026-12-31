#--Brute Froce Approach --#
def longest_consecutive(nums):
    nums=list(set(nums))
    nums.sort()
    n=len(nums)
    count=1
    maxi=0
    for i in range(n):
        if i<n-1:
            if nums[i+1]-nums[i]==1:
                count += 1
            else:
                count =1
            if count > maxi:
                maxi=count
    return maxi
nums=[100,4,200,1,3,2]
print(longest_consecutive(nums))
#--Time Complexity is O(n log n ) because of sorting and traversing the entire set..
#--Space    Complexity is O(n) because of using the set to store non-duplicate elements..

#--Optimal Approach --#
def longest_consecutive(nums):
    nums=list(set(nums)) #---can take 0(N) while checking it present inside the list or not..--#
    longest=0
    for current in nums:
        if current-1 not in nums:
            count=1
            while current+1 in nums:
                count += 1
                current = current+1
            if count>longest:
                longest=count
    return longest
nums=[100,4,200,1,3,2]
print(longest_consecutive(nums))
#--Time complexity is O(N)--#
#--Space Complexity is O(N)--#
#--for checking the element inside the list it take O(N) time Complexity..--#