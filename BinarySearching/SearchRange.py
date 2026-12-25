def firstOccurence(nums,target):
    result= -1
    l=0
    r=len(nums)-1
    while l<=r:
        mid=(l+r)//2
        if nums[mid]==target:
            result=mid
            r=mid-1
        elif nums[mid]<target:
            l=mid+1
        else:
            r=mid-1
    return result
def lastOccurence(nums,target):
    result = -1
    l=0
    r=len(nums)-1
    while l<=r:
        mid=(l+r)//2
        if nums[mid]==target:
            result=mid
            l=mid+1
        elif nums[mid]<target:
            l=mid+1
        else:
            r=mid-1
    return result
def searchRange(nums,target):
    return [firstOccurence(nums,target),lastOccurence(nums,target)]
if __name__ == "__main__":
    print(searchRange([5,7,7,8,8,10], 8)) 
    print(searchRange([5,7,7,8,8,10], 7))  
    print(searchRange([5,7,7,8,8,10], 6))  