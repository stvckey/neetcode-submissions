class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashset = {}
        buckets = [[] for _ in range(len(nums)+1)]

        for num in nums:
            if num not in hashset:
                hashset[num] = 0
            else:
                hashset[num] += 1
        
        for key, freq in hashset.items():
            buckets[freq].append(key)

        res = []

        for i in reversed(range(len(nums))):
            if buckets[i]:
                for value in buckets[i]:
                    if len(res) < k:
                        res.append(value)

        return res

            
            