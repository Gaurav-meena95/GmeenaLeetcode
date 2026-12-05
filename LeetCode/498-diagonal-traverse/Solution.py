class Solution:
    def findDiagonalOrder(self, mat: list[list[int]]) -> list[int]:
        row = len(mat)
        col = len(mat[0])
        d = {}
        ans = []
        for i in range(row):
            for j in range(col):
                if i+j in d:
                    d[i+j].append(mat[i][j])
                else:
                    d[i+j] = [mat[i][j]]
        for i in d:
            if i % 2 == 1:
                ans.extend(d[i])
            else:
                while d[i]:
                    ans.append(d[i].pop())
        return ans