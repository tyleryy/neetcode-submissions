class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        cars = sorted(zip(position, speed), reverse=True) # nlogn
        cnt = 0

        # treat as linear equation
        # speed*x + pos = target
        # solve for x / time

        # if has shorter time until target, it will meet car in front

        stack = []

        for c in cars:
            time_til_target = (target - c[0]) / c[1]
            if len(stack) > 0 and time_til_target <= stack[-1]:
                continue
            stack.append(time_til_target)
        return len(stack)


        