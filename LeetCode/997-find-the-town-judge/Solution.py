class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        count = [0] * (n + 1)
        for u,v in trust:
            count[u] -= 1
            count[v] += 1

        ans = -1
        for i in range(len(count)):
            if count[i] == n-1:
                ans = i 
        return ans