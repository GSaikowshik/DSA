def moveZeros(nums):
    l=0
    for r in range(len(nums)):
        if nums[r] != 0:
            nums[l],nums[r] = nums[r],nums[l]
            l += 1
    return nums
    
if __name__ == "__main__":
    nums=[0,1,0,3,12]
    print(moveZeros(nums))

"""
In this problem i used two pointer pattern (Fast and slow).
"""