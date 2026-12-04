class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        n = len(matrix)
        m = len(matrix[0])
        dir = 0
        top = 0
        down = n - 1
        left = 0
        right = m - 1
        ans = []
        while top <= down and left <= right :
            if dir == 0:
                for i in range(left,right+1):
                    ans.append(matrix[top][i])
                top += 1
            elif dir == 1:
                for i in range(top,down+1):
                    ans.append(matrix[i][right])
                right -= 1
            elif dir == 2:
                for i in range(right,left -1,-1):
                    ans.append(matrix[down][i])
                down -= 1
            elif dir == 3:
                for i in range(down,top -1, -1):
                    ans.append(matrix[i][left])
                left += 1
            dir = ( dir + 1)%4
        return ans