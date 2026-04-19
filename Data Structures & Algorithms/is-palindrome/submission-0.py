class Solution:
    def isPalindrome(self, s: str) -> bool:
            cleaned = "".join(ch for ch in s if ch.isalnum())
            left = 0
            right = len(cleaned) - 1
            while left < right:
                
                if cleaned[left].lower() != cleaned[right].lower():
                    return False
                left += 1
                right -= 1
            return True