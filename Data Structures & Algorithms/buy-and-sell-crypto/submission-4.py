class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        currentHighest = 0
        currentLowest = float('inf')
        maxProfit = 0

        for item in prices:
            if item < currentLowest:
                currentLowest = item
                currentHighest = 0
                print(f"Current lowest is: {currentLowest}")
            if item >= currentHighest:
                currentHighest = item
                print(f"Current highest is: {currentHighest}")
                profit = currentHighest - currentLowest
                print(f"Current profit is: {profit}")
                if profit > 0 and profit > maxProfit:
                    maxProfit = profit
                    print(f"Current maxProfit is: {maxProfit}")

        return maxProfit