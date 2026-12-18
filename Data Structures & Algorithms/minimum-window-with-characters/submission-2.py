from collections import defaultdict

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        
        shortest = "-" *len(s)

        l = 0
        freq = defaultdict(int)
        for c in t:
            freq[c] += 1

        curr = freq.copy()
        while l < len(s):
            
            r = l
            
            if s[l] in curr:

                while r < len(s):
                    if s[r] in curr:
                        # print(curr)
                        curr[s[r]] -= 1
                        if curr[s[r]] == 0:
                            del curr[s[r]]
                        
                        if len(curr) == 0:
                            curr = freq.copy()
                            if r - l < len(shortest):
                                shortest = s[l:r+1]
                            break
                    r += 1
            l += 1
        
        if shortest[0] == "-":
            return ""
        
        return shortest