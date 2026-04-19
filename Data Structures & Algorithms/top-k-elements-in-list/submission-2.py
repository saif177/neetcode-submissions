from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        buckets = [0] * (len(nums) + 1)

        for num, freq in counter.items():
            if buckets[freq] == 0:
                buckets[freq] = [num]
            else :
                buckets[freq].append(num)
        res = []
        for index in range(len(buckets)-1, -1, -1):
            if buckets[index] != 0:
                for i in buckets[index]:
                    res.append(i)
                    if len(res) == k:
                        return res
        return res