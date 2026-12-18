class Solution:

    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        prefix = 1
        for i, n in enumerate(nums):
            res[i] *= prefix
            prefix *= n
        postfix = 1
        for i in range(len(nums)-1, -1, -1): # extend to -1 to get teh 0-index
            res[i] *= postfix
            postfix *= nums[i]
        return res