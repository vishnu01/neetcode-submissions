class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sc = Counter()
        for ch in s: sc[ch]+=1
        for ch in t:
            if sc[ch]==1: sc.pop(ch)
            else:
             sc[ch]-=1
        return len(sc)==0