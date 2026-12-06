def threesum(nums):
    nums.sort()
    result=[]
    for i in range(len(nums)):
        if nums[i]>0:
            break
        if i>0 and nums[i]==nums[i-1]:
            continue
        l=i+1
        r=len(nums)-1
        while l<r:
            total=nums[i]+nums[l]+nums[r]
            if total == 0:
                result.append([nums[i],nums[l],nums[r]])
                l+=1
                r-=1
                while l<r and nums[l]==nums[l-1]:
                    l+=1
                while l<r and nums[r]==nums[r+1]:
                    r-=1
            elif total<0:
                l+=1
            else:
                r-=1
    return result

if __name__ == "__main__":
    nums=[-2, 0, 0, 2, 2]
    print(threesum(nums))
"""
In this problem i used two pointers pattern and
in this problem our main goal is to get the sets of elements where there total == 0
the apporach is 
1.sort the number first
2.in this problem, we use i,l,r because i is the fixed point and l and r is the actual pointers 
where they access the elements according to the conditions
i is the fixed starting index,l starts at i + 1,r starts at the last index.
3.check whether the nums[i]>0 because after sorting all the conditions will fail to total equals to zero
"""