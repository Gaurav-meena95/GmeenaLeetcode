class Solution:
    def rob(self, nums: list[int]) -> int:
        
        n = len(nums)
        dp1 = [-1] * (n + 1)
        dp2 = [-1] * (n + 1)
        if n < 2:
            return  max(nums)
        def fn(i,arr,dp):

            if i >= len(arr):
                return 0
            if dp[i] != -1:
                return dp[i]
            rob = arr[i] + fn(i + 2,arr,dp)
            skip =  fn(i + 1,arr,dp)
            dp[i] = max(rob,skip)
            return dp[i]
        return max(fn(0,nums[1:],dp1), fn(0,nums[:n-1],dp2))