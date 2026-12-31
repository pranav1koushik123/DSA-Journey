"""Given an array nums containing n distinct numbers
in the range [0, n], return the only number
in the range that is missing from the array."""

#-One problem can be solved in different ways by using diffrent approach --#
#--Will have same complexity but differ in approach mainly for exploring..--#

# - 1-Approach --Using the summ method
#--Where we calculate the summ of 1-n numbers then we add the all the values inside the array
#--Then we calculate the difference and difference the final answer..--#
def missing_number(nums):
    summ=0
    s_nums=0
    n=len(nums)
    for i in range(1,n+1):
        summ = summ+i
    for j in range(n):
        s_nums += nums[j]
    return summ - s_nums
nums = [3,0,1]
print(missing_number(nums))
#--Time complexity is O(n)
#--Space complexity is O(1) NO Extra Space is used..--#

#-2.Approach --Using the sorting method --#
#--here we sort the entire array and then we calcuate the difference of the sorted number inside the array if the next number doest not exist we return that number..--#
def missing_number(nums):
    n=len(nums)
    nums.sort()
    if nums[0] != 0 :
        return 0
    for j in range(n-1):
            if nums[j+1] - nums[j] != 1 :
                return nums[j]+1
            
nums=[3,0,1]
print(missing_number(nums))
#--Time complexity is O(n log n ) More thaN o(n)
#--Space Complexity is O(1) --No extra space is used..---3

#--3.Approach ⭐⭐⭐(Bit Manipulation)--3
#--XOR operation--#
def missing_number(nums):
    xor = 0
    n=len(nums)
    xor2=0
    for i in range(n+1):
        xor ^= i
    for i in range(n):
        xor2 ^= nums[i]
    return xor^xor2 
nums=[3,0,1]
print(missing_number(nums))
#--Time Complexity is O(n) Traversing the entire array here--#
#--Space Complexity is O(1) No extra space is we have used..---#

#--⭐⭐-Learn The bitmanipulation things like XOR,NOT,AND,LEFT SHIFT,RIGHT SHIFT,Use cases and all techniques of it..--#