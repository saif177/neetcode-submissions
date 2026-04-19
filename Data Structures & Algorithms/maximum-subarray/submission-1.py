class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        temp = 0
        res = float('-inf')
        for i in nums:
            temp += i
            res = max(temp, res)
            if temp < 0 :
                temp = 0
        return res