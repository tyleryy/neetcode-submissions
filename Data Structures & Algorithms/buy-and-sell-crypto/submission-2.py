class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0

        left = 0
        right = 0
        
        while right < len(prices):
            
            if prices[left] < prices[right]: # optimal: buy low sell high
                curr = prices[right] - prices[left]
                profit = max(profit, curr)
            else:
                # buying high selling low (unoptimal)
                # right is new min

                left = right
            right += 1 
        return profit

        