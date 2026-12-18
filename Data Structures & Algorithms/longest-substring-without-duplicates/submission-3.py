class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        mem = set()
        tot = 0
        l = 0
        r = l
        while r < len(s):

            while s[r] in mem:
                mem.remove(s[l])
                l += 1
            mem.add(s[r])
            r += 1
            tot = max(len(mem), tot)
        return tot


        