class Solution:
    def hammingWeight(self, n: int) -> int:
        
        cnt = 0
        while n > 0:
            digit = n % 2
            if digit == 1:
                cnt += 1
            n //= 2
        
        return cnt