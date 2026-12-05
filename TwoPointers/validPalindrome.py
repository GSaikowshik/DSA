def validPalindrome(s):
    l=0
    r=len(s)-1
    while l<r:
        if not s[l].isalnum():
            l+=1
        elif not s[r].isalnum():
            r-=1
        elif s[l].lower()!=s[r].lower():
            return False
        else:
            l+=1
            r-=1

    return True
if __name__ == "__main__":
    s="A man, a plan, a canal: Panama"
    print(validPalindrome(s))
    print(validPalindrome("racecar"))
    print(validPalindrome("hello"))
    print(validPalindrome(".,"))
"""
I used Two pointer pattern to solve this problem . 
In this problem .isalnum() is used to remove the special characters(",","","@")
 and check wheathe number or character.
.lower() is used to convert all letter to lowercase.

"""