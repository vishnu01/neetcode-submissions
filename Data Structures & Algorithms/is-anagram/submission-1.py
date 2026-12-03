class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d = [0]*26
        if len(s)!=len(t): return False
        for i in range(len(s)):
            d[ord(s[i])-ord('a')]+=1
            d[ord(t[i])-ord('a')]-=1
        for cnt in d:
            if cnt!=0: return False
        return True