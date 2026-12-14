def fn(n,mat):
    if n <= 1:
        return 1
    arr = []
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            if mat[i][j] == '1':
                # for c in range()
                arr.append([i,j])
    
    m = len(arr)
    count = [0] *( m + 1)
    for u,v in arr:
        count[u] -= 1
        count[v] += 1
    ans = -1
    p = len(count)
    for i in range(p):
        if count[i] == p-1:
            ans = i
    return ans
        
    
    
    
    
n = int(input())
mat = []
for _ in range(n):
    s = input()
    mat.append([i for i in s])
print(fn(n,mat))

        
    
        