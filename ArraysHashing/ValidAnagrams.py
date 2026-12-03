def isValidAnagram(s,t):
    if len(s) != len(t):
        return False
    map_s = dict()
    map_t = dict()
    for char in s:
        map_s[char]=map_s.get(char,0)+1
    for char in t:
        map_t[char]=map_t.get(char,0)+1
    for key in map_s:
        if map_s[key] != map_t.get(key,0):
            return False
    return True
if __name__ == "__main__":
    s="anagram"
    t="nagarai"
    print(isValidAnagram(s,t))
"""
I used Hashmaps for this . Remember Hashmaps and Dictories are same Don't get confused.
"""
         