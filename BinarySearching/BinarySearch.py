def binarySearch(nums,target):
    l=0
    r=len(nums)-1
    while l<= r:
        mid = (l+r)//2
        if nums[mid] == target :
            return mid
        elif nums[mid] > target :
            r = mid - 1
        else :
            l = mid + 1
    return -1
if __name__ == "__main__":
    nums = [-1, 0, 3, 5, 9, 12]
    target = 9
    print(binarySearch(nums,target))
    print(binarySearch([1, 3, 5, 7, 9], 7))
    print(binarySearch([1, 3, 5, 7, 9], 4))
"""
In this problem i used binary search to solve . time complexity : O(logn)
space complexity : O(1)
remember the pointers will move according to condition so that we can find target easily 

conditions                pointer movement
nums[mid]==target         return mid
nums[mid]<target          l = mid+1
nums[mid]>target          r = mid-1
Target Not Found          return -1

"""