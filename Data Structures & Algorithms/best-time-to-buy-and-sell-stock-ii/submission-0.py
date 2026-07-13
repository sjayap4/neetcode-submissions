class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        profit = 0
        end = len(prices)

        for r in range(1,end):
            if prices[l]<prices[r]:
                profit += prices[r]-prices[l]
                l = r
            else:
                l = r
        return profit