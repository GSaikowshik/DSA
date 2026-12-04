def topKFreq(nums,k):
    r=dict()
    for i in nums:
        r[i]=r.get(i,0)+1
    sorted_items=sorted(
        r.items(),
        key= lambda items:items[1],
        reverse=True
    )
    result=[num for num,count in sorted_items[:k]]
    return result
if __name__ == "__main__":
    nums = [7, 7, 7, 8, 8, 9, 9, 9, 9, 10]
    k = 2
    print(topKFreq(nums,k))
"""
In this program we used hashmaps to solve the problem firstly we implemented a empty dictionory(r),
after that we count the frequency of the numbers ,
we sort the elements in reverse order in the dictoniory using their frequenicies because to get top k frequencies.
"""