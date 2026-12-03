def twoSum(list:nums,target):
    r = dict()
    for i,n in enumerate(nums):
        diff = target -n        
        if diff in r:
            return [i,r[diff]]
        r[n]=i
    return []
if __name__ == "__main__":
    nums=[1,2,3,4,5]
    target=9
    print(twoSum(nums,target))

"""
I used Hashmaps for solving this problem enumerate keyword is used.
"""