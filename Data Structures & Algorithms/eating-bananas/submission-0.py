import math 

class Solution:

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # lower bound = 1
        # upper bound = max pile
        # h >= len(piles), cause can only work on 1 pile each hour
        # bin. search on lower and upper bound for k
        # time: O(p * log(max(p)))
        
        
        l, r = 1, max(piles)

        res = r

        while l <= r: # binary search on k (rate of eating bananas)

            mid = ((r-l) // 2) + l

            totalHours = 0

            for p in piles:
                totalHours += math.ceil(float(p) / mid)
            
            if totalHours <= h:
                res = mid
                r = mid - 1 # check left side, decreasing k to find min
            else:
                l = mid + 1 # check right side, increasing k to remove more piles
        return res