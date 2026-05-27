class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ''.join(char for char in s if char.isalnum())
        s = s.lower()
        reversed = s[::-1]

        for i in range(len(s)):
            if s[i] != reversed[i]:
                return False

        return True