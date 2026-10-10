
class Solution:
    def isPalindrome(self, x: int) -> bool:
        original = x
        result = 0

        while x > 0:
            reminder = x % 10
            x = x // 10
            result = result * 10 + reminder

        return result == original
