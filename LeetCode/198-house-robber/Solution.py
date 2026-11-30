class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [-1] * (n + 1)
        def fn(i):
            if i >= n :
                return 0
            if dp[i] != -1:
                return dp[i] 
            rob = nums[i] + fn(i + 2)
            skip = fn(i + 1 )
            dp[i] =  max(rob,skip)
            return dp[i]
        return fn(0)