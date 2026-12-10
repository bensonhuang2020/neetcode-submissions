class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        curr_min = prices[0]
        for i in range(1, len(prices)):
            if prices[i] < curr_min:
                curr_min = prices[i]
            res = max(res, prices[i] - curr_min)
        return res