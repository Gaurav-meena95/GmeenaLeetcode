class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def countInvertedpraymid(grid):
            n = len(grid)
            m = len(grid[0])
            dp = [row[:] for row in grid]
            count = 0
            for i in range(1, n):
                for j in range(1, m - 1):
                    if dp[i][j] and dp[i - 1][j]:
                        dp[i][j] = min(dp[i - 1][j - 1], dp[i - 1][j + 1]) + 1
                        count += dp[i][j] - 1
            return count

        ans = countInvertedpraymid(grid)
        ans += countInvertedpraymid(grid[::-1])
        return ans