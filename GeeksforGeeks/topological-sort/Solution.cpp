class Solution:
    def topoSort(self, adj: list[list[int]]) -> list[int]:
        ans = []
        vis = [False]* len(adj)
        def dfs(node):
            if not vis[node]:
                vis[node] = True
                for d in adj[node]:
                    if not vis[d]:
                        dfs(d)
                ans.append(node)
            
        
        for i in range(len(adj)):
            if not vis[i]:
                dfs(i)
        final = []
        while ans:
            final.append(ans.pop())
        return final
            
            