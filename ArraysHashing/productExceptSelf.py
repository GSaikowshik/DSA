def productExceptSelf(nums):
    n=len(nums)
    r=[1]*n
    l=[1]*n
    for i in range(1,n):
        r[i]=r[i-1]*nums[i-1]
    for i in range(n-2,-1,-1):
        l[i]=l[i+1]*nums[i+1]
    result=[]
    for i in range(n):
        result.append(r[i]*l[i])
    return result    
if __name__ == "__main__":
    nums = [1, 2, 3, 4]
    print(productExceptSelf(nums))