def findMinRotatedSortedArray(nums):
    n=len(nums)
    l=0
    r=n-1
    while l<r:
        mid=(l+r)//2
        if nums[mid]>nums[r]:
            l=mid+1
        else:
            r=mid
    return nums[l]
if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5]
    print(findMinRotatedSortedArray(nums))