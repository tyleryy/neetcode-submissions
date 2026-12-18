class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        encoding = {}

        for c in s:
            if c in encoding:
                encoding[c] += 1
            else:
                encoding[c] = 1
        
        for c in t:
            if c in encoding:
                encoding[c] -= 1
            else:
                return False
        for e in encoding:
            if encoding[e] != 0:
                return False
        return True
        
