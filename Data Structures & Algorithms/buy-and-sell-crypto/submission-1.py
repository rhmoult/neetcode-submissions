class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # We want to know the lowest price and subsequent highest price
        # We can track the lowest price and then start tracking the highest
        # The difference is the max profit.
        l = 0
        r = l + 1
        maxProfit = 0
        while l < r and r < len(prices):
            if prices[l] < prices[r]:
                profit = prices[r] - prices[l]
                if profit > maxProfit:
                    maxProfit = profit
            if prices[r] < prices[l]:
                l = r
            r += 1
            
        return maxProfit