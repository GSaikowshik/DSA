def LongSubstringWithoutRepeatingChars(s):
    l=0
    longest=0
    n=len(s)
    sett=set()
    for r in range(n):
        while s[r] in sett:
            sett.remove(s[l])
            l+=1
        w=(r-l)+1
        longest=max(longest,w)
        sett.add(s[r])
    return longest
if __name__ == "__main__":
    s="abcabcbb"
    print(LongSubstringWithoutRepeatingChars(s))
""" I USED SLIDING WINDOW PATTERN"""