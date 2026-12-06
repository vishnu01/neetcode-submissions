class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {'(':')','{':'}','[':']'}
        for ch in s:
            if ch in pairs.keys():
                stack.append(ch)
            elif stack and pairs[stack[-1]]==ch:
                stack.pop()
            else: return False
        return len(stack)==0