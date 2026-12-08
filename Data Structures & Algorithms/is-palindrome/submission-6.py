class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1

        # Stop in the middle, since by then 
        # every pair would have been checked
        while left < right:
            # To check if smth is a charac
            while left < right and not s[left].isalnum():
                left += 1
                # move to next pointer
            
            while left < right and not s[right].isalnum():
                right -= 1

            if s[left].lower() != s[right].lower():
                return False
            # Increment / Decrement the pointers
            left += 1
            right -= 1
        return True
