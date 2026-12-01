class Solution:
    def isPalindrome(self, s: str) -> bool:
        chars = []

        for char in s:
            if char.isalnum():
                chars.append(char.lower())
                
        if not chars:
            return True

        n = len(chars)
        
        for i in range(n):
            if i >= n-i-1:
                return True
            elif chars[i] != chars[n-i-1]:
                return False