def maxSubArraySumSizeK(nums,k):
    current_sum=sum(nums[:k])
    max_sum=current_sum
    for i in range(0,len(nums)-k):
        current_sum-=nums[i]
        current_sum+=nums[i+k]
        if current_sum>max_sum:
            max_sum=current_sum
    return max_sum
if __name__ == "__main__":
    nums=[-2,1,-3,4,-1,2,1,-5,4]
    k=3
    print(maxSubArraySumSizeK(nums,k))
"""
In this problem i used sliding window pattern .
"""