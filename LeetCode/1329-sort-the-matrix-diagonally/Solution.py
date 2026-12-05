class Solution:
    def diagonalSort(self, mat: list[list[int]]) -> list[list[int]]:
        n = len(mat)
        m = len(mat[0])
        d = {}
        for i in range(n):
            for j in range(m):
                res = i - j
                if res in d:
                    d[res].append(mat[i][j])
                else:
                    d[res] = [mat[i][j]]
        for i in d:
            d[i].sort()
        for i in range(n-1,-1,-1):
            for j in range(m-1,-1,-1):
                res = i - j
                mat[i][j] = d[res].pop()
        return mat