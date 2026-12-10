def minimumSizeSubarraySum(nums,target):
    l=0
    sum=0
    min_length=float('inf')
    for r in range(len(nums)):
        sum += nums[r]
        while sum >= target:
            min_length=min(min_length,r-l+1)
            sum -= nums[l]
            l += 1
    return min_length if min_length<float('inf') else 0
if __name__ == "__main__":
    nums= [2,3,1,2,4,3]
    target = 7
    print(minimumSizeSubarraySum(nums,target))
"""
In this problem i use slinding window pattern , 
according to question: we need find minimum subarray size whose sum is equal to the target or  we need to return 0
Approach:
first I created a sliding window intial from index 0 
then took two sides of window as l and r 
we need to sum of the elements in the window and compare with the target
if the sum is equal to target then we need to find the minumum window size or sub array size.
Window Size = r-l+1

"""