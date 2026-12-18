class Solution:
    def hammingWeight(self, n: int) -> int:
        
        cnt = 0
        while n :
            n &= n - 1 # skips 0 bits and count 1 bits
            cnt += 1
        
        return cnt