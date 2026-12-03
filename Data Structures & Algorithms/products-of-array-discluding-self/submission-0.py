class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeros = []
        for i in range(len(nums)):
            if nums[i]==0:
                zeros.append(i)
        if len(zeros)>1: return [0]*len(nums)
        elif len(zeros)==1:
            res = [0]*len(nums);res[zeros[0]]=1
            for i in range(len(nums)):
                if i!=zeros[0]: res[zeros[0]]*=nums[i]
            return res
        else:
            p = 1
            for num in nums: p*=num
            res = nums[:]
            for i in range(len(res)):
                res[i]=p//res[i]
            return res
