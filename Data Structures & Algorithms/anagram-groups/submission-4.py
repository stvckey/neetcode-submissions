class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashset = {}

        for string in strs:
            sorted_str = "".join(sorted(string))
            if sorted_str not in hashset:
                hashset[sorted_str] = [string]
            else:
                hashset[sorted_str].append(string)
        
        res = []

        for group in hashset:
            res.append(hashset[group])

        return res