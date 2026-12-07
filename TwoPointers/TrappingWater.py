def trappingWater(h):
    n=len(h)
    l=[0]*n
    r=[0]*n
    l[0]=h[0]
    for i in range(1,n):
        l[i]=max(l[i-1],h[i])
    r[n-1]=h[n-1]
    for i in range(n-2,-1,-1):
        r[i]=max(r[i+1],h[i])
    water=0
    for i in range(n):
        water += min(l[i],r[i])-h[i]
    return water
if __name__ == "__main__":
    h=[4,2,0,3,2,5]
    print(trappingWater(h))
"""
In this problem i used two pointer patterns.
we need to building the total number of units of water trapped between the buildings of different heights.
"""