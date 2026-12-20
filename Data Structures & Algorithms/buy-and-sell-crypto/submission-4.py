class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        minProfit = prices[0]
        for price in prices:
            minProfit = min(price, minProfit)
            maxProfit = max(maxProfit, price - minProfit)

        return maxProfit