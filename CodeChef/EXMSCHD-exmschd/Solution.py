from collections import deque
t = int(input())
for _ in range(t):
    n,m = map(int,input().split())
    adj = [[] for _ in range(n + 1)]
    for _ in range(m):
        u,v = map(int,input().split())
        adj[u].append(v)
        adj[v].append(u)
    visted = [-1] * (n + 1)
    is_poss = True
    for start in range(1,n+1):
        if visted[start] != -1:
            continue
        visted[start] = 0
    
        q  = deque([start])
        while q and is_poss:
            curr = q.popleft()
            for d in adj[curr]:
                if visted[d] == -1:
                    visted[d] = 1 - visted[curr]
                    q.append(d)
                elif visted[d] == visted[curr]:
                    is_poss = False
                    break
    if is_poss:
        print('YES')
    else:
        print('NO')
        
    
    
        
    