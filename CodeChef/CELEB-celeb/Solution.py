def fn(n,mat):
    if n == 1:
        return 0
    for c in range(n):
        is_celebrity = True
        for i in range(n):
            if i == c:
                continue
            if mat[i][c] != '1' or mat[c][i] != '0':
                is_celebrity = False
                break
        if is_celebrity:
            return c
    return -1
    
    
    
    
n = int(input())
mat = []
for _ in range(n):
    s = input()
    mat.append([i for i in s])
print(fn(n,mat))

        
    
        