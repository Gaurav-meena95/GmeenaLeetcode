class Solution:
    def maxArea(self, height: list[int]) -> int:
        ans = 0
        n = len(height)
        l = 0
        r = n - 1
        while l < r:
            ans = max(ans,min(height[l],height[r]) * (r - l))
            if height[l] < height[r]:
                l += 1
            elif height[l] > height[r]:
                r -= 1
            else:
                if  l + 1 < r and height[l + 1] < height[r]:
                    l += 1
                else:
                    r -= 1
        return ans