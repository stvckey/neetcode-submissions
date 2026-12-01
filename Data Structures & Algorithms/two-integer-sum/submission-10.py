class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashset = {}
        n = len(nums)

        for i in range(n):
            difference = target - nums[i]
            if difference not in hashset:
                hashset[nums[i]] = i
            else:
                return [hashset[difference], i]