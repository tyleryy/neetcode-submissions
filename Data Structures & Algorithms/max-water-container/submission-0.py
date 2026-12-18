class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # Area = (j - i) * min(height[j], height[i])
        # width is indices and height is the smaller of the two bars


        # wider will yield more area
        # narrower beats wider bars only if they are taller 

        # solution: converge to the two tallest incrementally
        # always going narrower but changing the min height for potential to increase area

        l = 0
        r = len(heights) - 1
        max_area = 0

        while l < r:

            area = (r-l) * min(heights[l], heights[r])
            max_area = max(max_area, area)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        
        return max_area

