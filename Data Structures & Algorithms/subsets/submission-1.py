class Solution:

    def subsets(self, nums: List[int]) -> List[List[int]]:
        # O(2^n) runtime O(n) memory

        res = [] # group of subsets

        subset = [] # the palette / volatile memory (use the same list each recur call)

        def dfs(i):
            if i >= len(nums):
                res.append(subset.copy())
                return
            
            # take
            subset.append(nums[i])
            dfs(i + 1)

            # ignore
            subset.pop() # pop so the next dfs call with 
            # reference to subset will have the prev elem. cleared
            dfs(i + 1)
        
        dfs(0)
        return res