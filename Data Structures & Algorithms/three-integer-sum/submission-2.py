class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        nums = sorted(nums)
        res = set()

        for i in range(n-2):
            left = i+1
            right = n-1

            while left<right:
                target = nums[i]+nums[left]+nums[right]
                
                if target == 0:
                    res.add((nums[i],nums[left],nums[right]))
                    left+=1
                    right-=1
                elif target < 0:
                    left+=1
                elif target > 0:
                    right -=1
        
        return list(map(list, res))


        