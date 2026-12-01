class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashmap = {}
        max_seq=0

        for num in nums:
            hashmap[num] = False

        for num in hashmap:
            curr_seq = 1
            next_num = num+1

            while next_num in hashmap and not hashmap[next_num]:
                curr_seq+=1
                hashmap[next_num] = True
                next_num +=1
            
            prev_num = num-1
            while prev_num in hashmap and not hashmap[prev_num]:
                curr_seq+=1
                hashmap[prev_num] = True
                prev_num -=1
            
            max_seq = max(max_seq, curr_seq)

        return max_seq
            
