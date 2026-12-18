class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        maxArr = []

        i = k - 1
        # print(i - (k - 1), i + 1)
        curr = max(nums[i - (k - 1): i + 1])
        maxI = nums.index(curr)
        maxArr.append(curr)
        while i < len(nums) - 1:
            
            i += 1

            if i > maxI:
                curr = max(nums[i - (k - 1): i + 1])
                maxI = nums.index(curr)
            
            if nums[i] > curr:
                curr = nums[i]
                maxI = i
            
            maxArr.append(curr)
        
        return maxArr