class Solution:
    def isPalindrome(self, s: str) -> bool:
        chars = []
        for char in s:
            if char.isalnum():
                chars.append(char.lower())
        
        n = len(chars)

        left = 0
        right = n-1

        while left<right:
            if chars[left] != chars[right]:
                return False
            else:
                left+=1
                right -=1
                
        
        return True
        