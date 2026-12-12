class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        costPrice = prices[0]
        for sellingPrice in prices:
            costPrice = min(costPrice, sellingPrice)
            maxProfit = max(maxProfit, sellingPrice - costPrice)
        return maxProfit

        
            