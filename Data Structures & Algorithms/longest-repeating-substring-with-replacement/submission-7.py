class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n= len(s)
        count = {}

        start = 0
        max_repeat = 0
        max_length = 0

        for end in range(n):
            count[s[end]] = count.get(s[end], 0) + 1

            max_repeat = max(count[s[end]], max_repeat)
            window = end - start + 1

            if (window - max_repeat) > k:
                count[s[start]] -= 1
                start += 1
        
            window = end - start + 1
            max_length = max(window, max_length)
        
        return max_length



