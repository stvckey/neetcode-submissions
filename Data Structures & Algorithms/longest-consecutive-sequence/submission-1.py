class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashmap = {}
        max_seq = 0

        for num in nums:
            hashmap[num] = False

        for num in nums:
            seq = 1
        
            next_num = num+1
            while next_num in hashmap and not hashmap[next_num]:
                hashmap[next_num] = True
                seq+=1
                next_num +=1

            prev_num = num-1
            while prev_num in hashmap and not hashmap[prev_num]:
                hashmap[prev_num] = True
                seq+=1
                prev_num -=1
            
            if seq>max_seq:
                max_seq=seq
        
        return max_seq


            

            
            