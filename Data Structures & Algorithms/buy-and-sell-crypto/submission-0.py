class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0

        left = 0
        right = 0

        while left < len(prices) and right < len(prices) :

            curr = prices[right] - prices[left]

            profit = max(curr, profit)

            if prices[left] > prices[right]: # buy high sell low (unoptimal)
                left += 1 # left needs to change
            else:
                right += 1 # else increase right
        


            

        return profit

        