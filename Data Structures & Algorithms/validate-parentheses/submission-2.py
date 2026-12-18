class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        # use stack because "correct order"
        # follows a LIFO order, with the last opening closed first by correct closing char

        
        for char in s:

            # if opening, we add to stack
            if char in ['(', '[', '{']:
                stack.append(char)
            # else we should remove from stack
            else:
                # removing from empty stack indicates out of order
                if len(stack) == 0: return False

                # remove in correct order else return False
                if char == '}' and stack[-1] == "{":
                    stack.pop()
                elif char == ')' and stack[-1] == "(":
                    stack.pop()
                elif char == ']' and stack[-1] == "[":
                    stack.pop()
                else:
                    return False
        # stack should be empty
        return len(stack) == 0