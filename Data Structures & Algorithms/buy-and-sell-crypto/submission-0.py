class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_val = prices[0];res = 0
        for i in range(1,len(prices)):
            curr_price = prices[i]
            res = max(res,curr_price-min_val)
            min_val = min(min_val,curr_price)
        return res
