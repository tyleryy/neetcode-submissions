class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        # intuition: take or skip value
        # covers all cases and then backtrack
        def backtrack(i, currTot, cache):
            if i >= len(nums):
                return
            # print(i, currTot, cache)
            if currTot < 0:
                return


            if currTot == 0:
                res.append(cache.copy()) # might need to copy
            else: # > 0
                # take
                cache.append(nums[i])
                backtrack(i, currTot - nums[i],cache)
                cache.pop()
                # skip
                backtrack(i + 1, currTot, cache)
        # for i in range(len(nums)):
        #     backtrack(i, target, [])
        backtrack(0, target, [])
        return res


