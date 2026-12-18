class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Idea: every sequence has a beginning
        # only check each beginning (i-1 not in set)
        # and count the length of each sequence

        mem = set(nums)

        cnt = 0
        for n in nums:
            
            if n - 1 not in nums: # beginning of sequence
                curr = 0
                i = n
                while i in nums: # count sequence length
                    curr += 1
                    i += 1
                cnt = max(cnt, curr)
        
        return cnt