class Solution:
    def trap(self, height: List[int]) -> int:
        # water for each individual block:
        # min(maxLeft, maxRight) - h[i]

        # two ptr: move the smaller one each time
        # and keep track of maxLeft and maxRight 
        # moving inward based on min of maxLeft and maxRight

        # because wider heights can lead to potentially more water blocks
        # and have more precendence
    
        l, r = 0, len(height) - 1
        total = 0
        leftMax, rightMax = height[l], height[r]
        while l < r:

            if leftMax < rightMax:
                l += 1
                leftMax = max(leftMax, height[l])
                total += leftMax - height[l]
            else:
                r -= 1
                rightMax = max(rightMax, height[r])
                total += rightMax - height[r]

        return total
            
            

