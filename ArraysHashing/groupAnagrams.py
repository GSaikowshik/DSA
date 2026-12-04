from collections import defaultdict
def groupAnagrams(strs:list(str))->list(list(str)):
    r=defaultdict(list)
    for word in strs:
        count=[0]*26
        for char in word:
            count[ord(char)-ord('a')] += 1
        r[tuple(count)].append(word)
    return list(r.values())

if __name__ == "__main__":
    strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
    print(groupAnagrams(strs))

""" I used hashmaps to solve this problems. remember used ASCII values too. ord('a')=97,
ord('b')=98,........       remember that in the problem they mentioned there is only lowercase letters only so we used 26 empty container to mark the count of each letter in the word ."""