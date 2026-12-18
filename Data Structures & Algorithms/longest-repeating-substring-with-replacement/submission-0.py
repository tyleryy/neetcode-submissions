from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        l,r = 0,0
        freq = defaultdict(int)
        tot = 0

        while r < len(s):
            
            freq[s[r]] += 1
            # r - l - 1 => len of substr
            # max(freq.values()) => # of most freq.
            # can't exceed k 
            print(r-l+1 - max(freq.values()))
            print(freq)
            while r-l+1 - max(freq.values()) > k:
                freq[s[l]] -= 1
                if freq[s[l]] == 0:
                    del freq[s[l]]
                l += 1
            
            # after cleaned up
            tot = max(tot, r-l+1)
            r+=1
        return tot
            


