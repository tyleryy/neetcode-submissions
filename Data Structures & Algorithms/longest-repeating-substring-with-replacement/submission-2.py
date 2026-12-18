from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        l,r = 0,0
        freq = defaultdict(int) # count freqs
        tot = 0
        maxf = 0

        while r < len(s):
            
            freq[s[r]] += 1
            maxf = max(maxf, freq[s[r]]) # will be most freq, cause called for each insert
            # r - l - 1 => len of substr
            # maxf => # of most freq.
            # can't exceed k 
            while r-l+1 - maxf > k:
                freq[s[l]] -= 1
                if freq[s[l]] == 0:
                    del freq[s[l]]
                l += 1
            
            # after cleaned up
            tot = max(tot, r-l+1)
            r+=1
        return tot
            


