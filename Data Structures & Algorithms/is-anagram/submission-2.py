class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        str_1 = s.lower()
        str_2 = t.lower()

        counts = [0]*26

        for char in str_1:
            counts[ord(char) - ord("a")] += 1

        for char in str_2:
            counts[ord(char) - ord("a")] -= 1

        for count in counts:
            if count != 0:
                return False
                
        return True
        
        