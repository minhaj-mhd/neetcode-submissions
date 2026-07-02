class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        returns = 0
        min_price = prices[0]

        for i in range(1,len(prices)):
            if prices[i] - min_price > returns :
                returns = prices[i] - min_price
            if prices[i] < min_price:
                min_price = prices[i]
        return returns
            
            
                
            
                     
        