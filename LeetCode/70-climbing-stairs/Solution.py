class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [-1] * (n + 1)
        def fn(i):
            if  i == n:
                return 1
            if i > n:
                return 0
            if dp[i] != -1:
                return dp[i]
        
            one = fn(i + 1)
            two = fn(i + 2)
            dp[i] =  one + two
            return dp[i]
        return fn(0)