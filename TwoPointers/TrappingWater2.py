def trappiingWater(h):
    l=0
    r=len(h)-1
    l_max=0
    r_max=0
    water=0
    while l<r:
        if h[l]<h[r] :
            if h[l]>l_max:
                l_max=h[l]
            else:
                water+=l_max-h[l]
            l+=1
        else:
            if h[r]>r_max:
                r_max=h[r]
            else:
                water+=r_max-h[r]
            r-=1
    
    return water
if __name__ == "__main__":
    h=[4, 2, 0, 3, 2, 5]
    print(trappiingWater(h))