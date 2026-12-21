def merge_two(nums1,nums2,m,n):
    i=m-1
    j=n-1
    h=len(nums1)-1
    while i>=0 and j>=0:
        if nums1[i]>nums2[j]:
            nums1[h]=nums1[i]
            i=i-1
            h=h-1
        else:
            nums1[h]=nums2[j]
            h=h-1
            j=j-1
    while i>=0:
        nums1[h]=nums1[i]
        h=h-1
        i=i-1
    while j>=0:
        nums1[h]=nums2[j]
        h=h-1
        j=j-1
    return nums1
nums1=[1,2,3,0,0,0]
nums2=[2,5,6]
m=3
n=3
print(merge_two(nums1,nums2,m,n))
