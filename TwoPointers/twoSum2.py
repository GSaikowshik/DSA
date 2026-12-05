def twoSum(s,target):
    l=0
    r=len(s)-1
    while l<r :
       total=s[l]+s[r]
       if total==target:
           return [l+1,r+1]
       elif total<target:
           l += 1
       else:
           r -= 1
    return []  
if __name__ == "__main__":
    s=[2,3,4,5]
    target=9
    print(twoSum(s,target))
"""
I used Two pointer pattern.
Note: the arrays already sorted and the index is started from 1 not 0 like usaual way.
"""