class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        start, end = 0, 1

        maxProfit = 0

        while end != len(prices):
            sell = prices[end]
            buy = prices[start]

            profit = sell - buy

            if profit < 0:
                start = end
                end+= 1
            else:
                end += 1

            maxProfit = max(profit, maxProfit)

        return maxProfit
        

            
                    