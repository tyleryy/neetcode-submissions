class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0

        left = 0
        right = 0
        
        # either continue to move left because unoptimal
        # or continue moving right if optimal
        while left < len(prices) and right < len(prices):

            curr = prices[right] - prices[left]

            profit = max(curr, profit)
            
            # change left if unoptimal (trying to convert to buy low sell high)
            # change right if optimal (searching for more profit)
            if prices[left] > prices[right]: # buy high sell low (unoptimal)
                left += 1 # left needs to change
            else:
                right += 1 # else increase right

        return profit

        