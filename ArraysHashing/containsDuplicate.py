def containsDuplicate(list:nums):
    r = set()
    for i in nums:
        if i in r:
            return True
        r.add(i)
    return False
if __name__ == "__main__":
    nums=[1,2,3,4]
    print(containsDuplicate(nums))
