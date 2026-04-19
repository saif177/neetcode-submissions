class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}
        for i in strs:
            counts = [0] * 26
            for j in i:
                counts[ord(j) - ord('a')] += 1
            res.setdefault(tuple(counts), []).append(i)
        return list(res.values())