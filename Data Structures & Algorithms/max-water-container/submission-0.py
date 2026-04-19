class Solution:
    def maxArea(self, heights: List[int]) -> int:
            left = 0
            right = len(heights) - 1
            res = 0
            while left < right :
                base = min(heights[left], heights[right])
                temp = base * (right - left)
                res = max(res, temp)
                temp = 0
                if heights[left] < heights[right]: left += 1
                else : right -= 1
            return res