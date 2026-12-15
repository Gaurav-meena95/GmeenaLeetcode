class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        n = len(land)
        m = len(land[0])
        directions = [(0,1),(1,0),(0,-1),(-1,0)]
        ans = []
        def dfs(i,j,r2,c2):
            r2 = max(i,r2)
            c2 = max(j,c2)
            land[i][j] = 0
            for u,v in directions:
                p = i + u
                q = j + v
                if p >= 0 and p < n and  q >= 0 and q < m and land[p][q] == 1:
                    r2,c2 = dfs(p,q,r2,c2)
            return r2,c2
        for i in range(n):
            for j in range(m):
                if land[i][j] == 1:
                    r1 = i
                    c1 = j
                    r2 = -1
                    c2 = -1
                    r2, c2 = dfs(i,j,r2,c2)
                    ans.append([r1,c1,r2,c2])
        return ans