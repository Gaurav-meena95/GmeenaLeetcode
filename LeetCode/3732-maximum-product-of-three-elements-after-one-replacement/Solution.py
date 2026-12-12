class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1 = -float('inf')
        max2 = -float('inf')
        for i in nums:
            val = abs(i)
            if val > max1:
                max2 = max1
                max1 = val
            elif val > max2:
                max2 = val
        if max1 * max2  < 0:
            return max1 * max2 * -(10**5)
        else:
            return max1 * max2 * 10**5