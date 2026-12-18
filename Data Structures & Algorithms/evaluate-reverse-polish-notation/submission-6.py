from math import ceil
class Solution:

    def evalRPN(self, tokens: List[str]) -> int:
        
        stack = []

        for t in tokens:

            if t not in ["/", "+", "-", "*"]:
                stack.append(int(t))
            else:
                if t == "+":
                    res = stack[-2] + stack[-1]
                elif t == "-":
                    res = stack[-2] - stack[-1]
                elif t == "*":
                    res = stack[-2] * stack[-1]
                elif t == "/":
                    # round towards 0
                    res = int(float(stack[-2]) / stack[-1])
                # remove operands
                stack.pop()
                stack.pop()

                # add result
                stack.append(res)
            
        return stack[-1]