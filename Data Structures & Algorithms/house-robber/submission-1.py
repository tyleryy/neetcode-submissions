class Solution:
    def rob(self, nums: List[int]) -> int:
        # take or don't
        # taking eliminates prev. hours (next = curr_i + i - 2)
        # skipping means u take previous + curr_i
        if len(nums) == 1:
            return nums[0]

        dp = [nums[0], max(nums[0], nums[1])]
        curr = 0
        for i in range(2, len(nums)):
            dp.append(max(nums[i] + dp[i-2], dp[i-1]))
            # dp[i] + dp[i-2] => take this one, so skip prev
            # dp[i-1] => skip curr, so take prev
        return dp[-1]