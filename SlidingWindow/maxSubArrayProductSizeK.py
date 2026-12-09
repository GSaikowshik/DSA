def maxSubArrayProductSizeK(nums,k):
    current_product= 1
    for i in range(0,k):
        current_product *= nums[i]
    max_product=current_product
    for i in range(0,len(nums)-k):
        current_product /= nums[i]
        current_product *= nums[i+k]
        if current_product > max_product :
            max_product = current_product
    return max_product
if __name__ == "__main__":
    nums=[2,3,-2,4]
    k=2
    print(maxSubArrayProductSizeK(nums,k))
