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
    return l
if __name__ == "__main__":
    nums = [4, 5, 6, 7, 0, 1, 2]
    print(findMinRotatedSortedArray(nums))