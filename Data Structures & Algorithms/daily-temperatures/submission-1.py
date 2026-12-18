class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [(-1, float("infinity"))]
        res = [0 for i in range(len(temperatures))]
        # Intuition: pop from stack if current temp > top of stack 

        for i, t in enumerate(temperatures):
            
            # cont. popping from stack if current temp is greater than head
            while t > stack[-1][1]:
                res[stack[-1][0]] = i - stack[-1][0]
                stack.pop()

            stack.append((i, t))
        
        return res

