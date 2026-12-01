class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_table = {}
        bucket = [[] for _ in range(len(nums)+1)]

        for num in nums:
            if num not in freq_table:
                freq_table[num] = 1
            else:
                freq_table[num] += 1

        for key, freq in freq_table.items():
            bucket[freq].append(key)
        
        res = []

        for i in reversed(range(len(bucket))):
            if bucket[i]:
                for value in bucket[i]:
                    if len(res) < k:
                        res.append(value)
        
        return res


            
            