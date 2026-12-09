class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}

        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c)-ord('a')] += 1
            tup_count = tuple(count)
            if tup_count not in result.keys():
                result[tup_count] = []
            
            result[tup_count].append(s)

        return list(result.values())