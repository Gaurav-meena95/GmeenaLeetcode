class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        n = len(board)
        m = len(board[0])
        curr = []
        def fn(i,j,idx):
            if idx == len(word):
                return True
            if i < 0 or j < 0 or i >= n or j >= m or board[i][j] == '#' or board[i][j] != word[idx]:
                return
            if len(word) == curr and  ''.join(curr) == word:
                return True
            curr.append(board[i][j])
            temp  = board[i][j]
            board[i][j] = '#'
            found = (
            fn(i + 1, j ,idx+1) or
            fn(i - 1, j,idx+1) or 
            fn(i , j - 1,idx+1) or 
            fn(i , j + 1,idx+1)
            )
            board[i][j] = temp 
            return found
        for i in range(n):
            for j in range(m):
                if board[i][j] == word[0] and fn(i,j,0):
                    return True
        return False