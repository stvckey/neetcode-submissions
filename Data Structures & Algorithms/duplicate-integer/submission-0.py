class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        n = len(nums)
        sorted_nums = sorted(nums)

        for i in range(n-1):
            if sorted_nums[i] == sorted_nums[i+1]:
                return True
        return False
         