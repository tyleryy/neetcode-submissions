class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        # two pointer init at both ends
        left = 0
        right = len(s) - 1

        # move towards middle
        while left < right:

            # if not alphanumeric, skip and continue
            if not s[left].isalnum():
                left += 1
                continue
            if not s[right].isalnum():
                right -=1
                continue
            

            # check if case-insensitive equality
            if s[left].lower() != s[right].lower():
                return False
            # continue loop
            left += 1
            right -= 1

        return True