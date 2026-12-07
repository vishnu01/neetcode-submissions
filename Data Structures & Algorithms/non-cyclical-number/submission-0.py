class Solution:
    def isHappy(self, n: int) -> bool:
        def sumofsquaresofnum(n):
            res = 0
            while n>0:
                res+=(n%10)**2
                n//=10
            return res
        slow = n
        fast = n
        while True:
            slow = sumofsquaresofnum(slow)
            fast = sumofsquaresofnum(sumofsquaresofnum(fast))
            if slow==1 or fast==1: return True
            if slow==fast:
                return False
        return False
            
