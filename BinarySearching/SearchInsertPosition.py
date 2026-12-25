def searchInsertPostion(nums,target):
    l = 0
    r = len(nums)-1
    while l<=r:
        mid = (l+r)//2
        if nums[mid]==target:
            return mid
        elif nums[mid]<target:
            l = mid+1
        else:
            r = mid -1
    return l
if __name__ == "__main__":
    print(searchInsertPostion([1, 3, 5, 6], 5))
    print(searchInsertPostion([1, 3, 5, 6], 2))
    print(searchInsertPostion([1, 3, 5, 6], 7))
    print(searchInsertPostion([1, 3, 5, 6], 0))
"""
In this problemi used Binary Search pattern to solve.
Remember the template it is same as BinarySearch.py problem but return l insited of -1
"""