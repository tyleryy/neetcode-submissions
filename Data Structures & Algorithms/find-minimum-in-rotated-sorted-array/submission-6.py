

class Solution:
    def findMin(self, nums: List[int]) -> int:
         # rotating is bringing n upper half elems to beginning
        l, r = 0, len(nums) - 1
        # favors upper
        target = nums[0]

        # converge to the sorted array part
        while l <= r:

            # end cond.
            if nums[l] < nums[r]: # asc sorted
                target = min(target, nums[l])
                break

            mid = (l+r) // 2  # prevent overflow by getting the diff between mid and left
            target = min(target, nums[mid]) # check mid as min

            # mid is potential min
            # check if min is upper or lower half
            if nums[mid] >= nums[l]: # in upper half
                # search right
                l = mid + 1 # 
            else:
                # search left
                r = mid - 1
        return target
            
        