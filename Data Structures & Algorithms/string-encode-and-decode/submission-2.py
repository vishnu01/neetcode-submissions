class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for string in strs:
            len_string = len(string)
            res.append(f"{len_string}#{string}")
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res = [];i=0
        while i<len(s):
            j=i
            # this is because count 
            # can be double or triple digit as well
            # so go until you find first '#'
            while s[j]!='#':
                j+=1
            length = int(s[i:j])
            res.append(s[j+1:j+1+length])
            i=j+1+length
        return res