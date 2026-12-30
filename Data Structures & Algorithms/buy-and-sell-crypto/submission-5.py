class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_Profit = 0
        min_Price = prices[0]
        for price in prices:
            min_Price = min(price, min_Price)
            max_Profit = max(max_Profit, price - min_Price)
        return max_Profit