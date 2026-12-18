class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        encoding = {}

        # get freq
        for c in s:
            if c in encoding:
                encoding[c] += 1
            else:
                encoding[c] = 1
        
        # subtract freqs
        for c in t:
            if c in encoding:
                encoding[c] -= 1
            else:
                return False
        
        # check if all 0
        for e in encoding:
            if encoding[e] != 0:
                return False
        return True
        
