class Solution:
    def climbStairs(self, n: int) -> int:
        # decision: 1 or 2 steps

        # recur equation
        # T(n) = T(n-1) + T(n-2) + 1 // distinct stairs for n-1 and n-2 steps
        # one unique step for each: n-2 -> 2 steps , n-1 -> 1 step
        if n == 1:
            return 1
        if n == 2:
            return 2
        # if n == 0:
        #     return 1
        return self.climbStairs(n-1) + self.climbStairs(n-2)

        