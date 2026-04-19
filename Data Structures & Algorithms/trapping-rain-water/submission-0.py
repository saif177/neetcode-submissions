class Solution:
    def trap(self, height: List[int]) -> int:
            n = len(height)

            leftMax = [0] * n
            rightMax = [0] * n

            res = 0

            # Build leftMax
            lmax = 0
            for i in range(n):
                leftMax[i] = lmax
                lmax = max(lmax, height[i])

            # Build rightMax
            rmax = 0
            for i in range(n - 1, -1, -1):
                rightMax[i] = rmax
                rmax = max(rmax, height[i])
            for i in range(n-1):
                water = min(leftMax[i], rightMax[i]) - height[i]
                if water > 0 :
                    res += water
            return res