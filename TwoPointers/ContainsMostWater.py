def containsMostWater(h):
    l=0
    r=len(h)-1
    max_area=0
    while l<r:
        w=r-l
        height=min(h[l],h[r])
        a=w*height
        max_area=max(max_area,a)
        if h[l]<h[r]:
            l+=1
        else:
            r-=1
    return max_area
if  __name__ == "__main__":
    h=[1,8,6,2,5,4,8,3,7]
    print(containsMostWater(h))
"""
In this problem i used two pointer pattern according we have to consider minimum of two pointers of height
we have find where can we find max area .
first lets understand the problem clearly 
there are different heights of poles beside eachother and are placed with equal width gap between them 
we have to find max area where we can able to contains most amount water by choosing the two height pools so that
we can able find maximun area to store water
note:
Area = width*height
"""