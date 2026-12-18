from collections import defaultdict
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        subFreq = defaultdict(int)

        for s in s1:
            subFreq[s] += 1
        
        l,r = 0,0
        superFreq = defaultdict(int)

        while r < len(s2):
            # handle char not in perm.
            # if not in permutation, all substrs before are invalid
            # jump to r
            if s2[r] not in subFreq:
                r += 1
                l = r
                superFreq.clear()
                continue
            
            # check for count
            superFreq[s2[r]] += 1
            while superFreq[s2[r]] > subFreq[s2[r]]:
                # similar logic to longest substring no dups
                # if freq of letter is over the freq in perm.
                # must remove the first occurrence (all substrs before it are invalid)
                superFreq[s2[l]] -= 1
                l += 1
                if superFreq[s2[l]] == 0:
                    del superFreq[s2[l]]

            if superFreq == subFreq:
                return True
            r+=1

        return False
        
        