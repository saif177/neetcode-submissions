from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for i in range(len(nums)+ 1)]

        for i in nums:
            count[i] = 1 + count.get(i, 0)
        
        for n, c in count.items():
            freq[c].append(n)

        res = []
        for j in range(len(freq)-1, 0, -1):
            for i in freq[j]:
                res.append(i)
                if len(res) == k :
                    return res
        return res
