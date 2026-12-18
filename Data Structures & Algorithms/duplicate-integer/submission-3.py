class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # sets are unordered and contain only unique elements
        # so converting to a set shouldn't change list length
        return len(set(nums)) < len(nums)