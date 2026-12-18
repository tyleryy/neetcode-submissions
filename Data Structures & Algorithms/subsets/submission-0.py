class Solution:

    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        res = [] # group of subsets

        subset = [] # the palette / volatile memory

        def dfs(i):
            if i >= len(nums):
                res.append(subset.copy())
                return
            
            # take
            subset.append(nums[i])
            dfs(i + 1)

            # ignore
            subset.pop()
            dfs(i + 1)
        
        dfs(0)
        return res