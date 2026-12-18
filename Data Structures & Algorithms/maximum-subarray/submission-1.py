class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # Kadane's Algorithm
        # extend array or start new array
        # if curSum is negative, start a new array
        # because extending will always be less than just starting anew (since curSum is negative)

        res = nums[0]
        curSum = 0

        for n in nums:
            if curSum < 0:
                curSum = 0
            curSum += n
            res = max(res, curSum)
        return res

            