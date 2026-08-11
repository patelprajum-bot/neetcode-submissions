class Solution:
    def isPalindrome(self, s: str) -> bool:
        p = "".join(i.lower() for i in s if i.isalnum())
        return p == p[::-1]