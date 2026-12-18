class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # intuition: work backwards from goal and check if reachable
        # if reachable, set new goal to be the reachable position
        # keep checking if position is reachable until index 0
        # building the path to the goal
        
        goal = len(nums) - 1
        for i in range(len(nums) - 2, -1, -1): # iterate backwards
            if i + nums[i] >= goal: # if can reach goal from current index
                goal = i # set as new goal (cause we know we can reach the prev. goal from this jump)
        return goal == 0



        

