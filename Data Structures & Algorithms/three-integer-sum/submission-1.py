class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        res = []
        for i in range(len(nums)):
            if len(nums) < 3:
                return []
            if i > 0 and nums[i] == nums[i - 1]:
                continue    
            first = nums[i]
            second = i + 1
            third = len(nums) - 1
            while second < third:
                if nums[second] + nums[third] + first > 0:
                    third -= 1
                elif nums[second] + nums[third] + first < 0:
                    second += 1
                else:
                    res.append([nums[second], nums[third], first])
                    third -= 1
                    second += 1
                    while nums[second] == nums[second - 1] and second < third:
                        second += 1
                
        return res
                    