def searchRotatedSortedArray(nums,target):
    n=len(nums)
    l=0
    r=n-1
    while l<r:
        mid=(l+r)//2
        if nums[mid]>nums[r]:
            l=mid+1
        else:
            r=mid
    min_i=l
    if min_i==0:
        l=0
        r=n-1
    elif target>=nums[0]:
        l=0
        r=min_i-1
    else:
        l=min_i
        r=n-1
    while l<=r:
        mid=(l+r)//2
        if nums[mid]==target:
            return mid
        elif nums[mid]<target:
            l=mid+1
        else:
            r=mid-1
    return -1
if __name__ == "__main__":
    print(searchRotatedSortedArray([4,5,6,7,0,1,2], 0))
    print(searchRotatedSortedArray([4,5,6,7,0,1,2], 4)) 
    print(searchRotatedSortedArray([4,5,6,7,0,1,2], 3))  
    print(searchRotatedSortedArray([1,2,3,4,5], 3))     
    print(searchRotatedSortedArray([3,1], 1))          