class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        max_area = 0
        left = 0
        right = n-1

        while left < right:
            area = min(heights[left], heights[right])*(right-left)
            if area > max_area:
                max_area = area
            
            if heights[left]>heights[right]:
                right-=1
            else:
                left+=1

        return max_area
