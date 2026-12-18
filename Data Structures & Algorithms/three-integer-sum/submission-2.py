class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        # a + b + c = 0
        res = []

        for i, a in enumerate(nums):
            # skip dups
            if i > 0 and nums[i-1] == nums[i]:
                continue

            # two sum sorted
            l = i + 1
            r = len(nums) - 1

            while l < r:
                tot = a + nums[l] + nums[r]

                if tot < 0:
                    l += 1
                elif tot > 0:
                    r -= 1
                else:
                    res.append([nums[l], nums[r], a])
                    # l and r in combo are a paired solution
                    # so we move both, (1 + 3 = 4, 1 must be with 3)
                    l += 1
                    r -= 1
                    # check dups again
                    while nums[l] == nums[l-1] and l < r:
                        l += 1
        
        return res
