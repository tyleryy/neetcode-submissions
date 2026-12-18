class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers) - 1

        while l < r:
            # if less, increase by moving l up
            if numbers[l] + numbers[r] < target:
                l += 1
            # if greater, decrease by moving r down
            elif numbers[l] + numbers[r] > target:
                r -= 1
            else:
                # will converge
                return l+1, r+1 # 1-indexed
        