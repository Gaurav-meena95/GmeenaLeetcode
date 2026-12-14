class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        indegre = [0]* (n + 1)
        outdegre = [0] * (n + 1)
        for u,v in trust:
            indegre[v] += 1
            outdegre[u] += 1
        ans = -1
        for i in range(1,n+1):
            if  indegre[i] == n-1 and outdegre[i] == 0:
                ans = i
        return ans