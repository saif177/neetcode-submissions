class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        st = set(nums)

        res = 0
        for n in nums:
            if n - 1 not in st:
                curr = n
                length = 1
                
                while curr + 1 in st:
                    length += 1
                    curr += 1
                res = max(length, res)
        return res