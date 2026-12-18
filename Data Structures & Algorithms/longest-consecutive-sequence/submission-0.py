class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        mem = set()
        cnt = 0
        for n in nums:
            mem.add(n)
            i = n
            behind = 0
            while i in mem:
                behind += 1
                i -= 1

            i = n
            front = 0
            while i in mem:
                front += 1
                i += 1
            
            cnt = max(behind + front - 1, cnt)
            
        return cnt
        