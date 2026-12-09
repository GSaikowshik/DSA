def maxAvgSubArray(nums,k):
    window_sum=sum(nums[:k])
    max_sum=window_sum
    for i in range(0,len(nums)-k):
        window_sum -= nums[i]
        window_sum += nums[i+k]
        if window_sum > max_sum:
            max_sum = window_sum
    return max_sum/k
if __name__ == "__main__":
    nums = [1,12,-5,-6,50,3]
    k = 4
    print(maxAvgSubArray(nums,k))