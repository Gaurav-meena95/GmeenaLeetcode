class Solution:
    def maximalNetworkRank(self, n: int, roads: list[list[int]]) -> int:
        adj =[[0]*n for _ in range(n)]
        deg = [0] * n
        for u,v in roads:
            adj[u][v] = 1
            adj[v][u] = 1
            deg[u] += 1
            deg[v] += 1
        ans = 0
        print(adj)
        for i in range(n):
            for j in range(i +1,n):
                if adj[i][j] == 1 and  adj[j][i] == 1:
                    ans = max(ans,deg[i] + deg[j] - 1)
                else:
                    ans = max(ans,deg[i] + deg[j])

        return ans