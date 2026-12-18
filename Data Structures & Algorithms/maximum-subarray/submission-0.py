class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # at negative either:
        # - add negative to subarray
        # - start new subarray
        res = nums[0]
        currSum = 0
        for n in nums:
            if currSum < 0:
                currSum = n
            else:
                currSum += n
            res = max(currSum, res)

        return res

            