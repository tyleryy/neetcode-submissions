class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        # intution
        idx = -1
        i = 0
        j = len(nums) - 1

        while i < j:

            mid = ((j-i) // 2) + i
            if nums[mid] == target:
                idx = mid
                break
                
            if nums[mid] < nums[j]: # in lower half
                if nums[mid] > target: # close around pivot
                    j = mid - 1
                else:
                    if nums[j] >= target: # wrapped around (left)
                        i = mid + 1
                    else: # in between mid and j (right)
                        j = mid - 1
            else: # in upper half
                if nums[mid] < target:
                    i = mid + 1
                else: # could wrap around
                    if nums[i] <= target: # to the left of mid
                        j = mid - 1
                    else: # to the right of mid
                        i = mid + 1
                            
        if nums[i] == target:
            idx = i
        
        return idx