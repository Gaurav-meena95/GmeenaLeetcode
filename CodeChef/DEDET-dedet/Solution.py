from collections import deque
def fn(n,sx,sy,ex,ey,bx,by):
    
    if sx == ex and sx == bx  and min(sy,ey) < by < max(sy,ey):
        pass
    elif sy == ey and sy == by  and min(sx,ex) < bx < max(sx,ex):
        pass
    else:
        return abs(sx-ex) + abs(sy - ey)
    
    q = deque([(sx-1,sy - 1,0)])
    vis = [[False]* n for i in range(n)]
    vis[sx - 1][sy - 1] = True
    tx,ty = ex - 1,ey - 1
    x_bx , x_by = bx - 1, by - 1
    while q:
        r,c,d = q.popleft()
        if (r,c) == (tx,ty):
            return d
        for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
            nr , nc = r + dr,c + dc
            if (0 <= nr < n 
            and 0 <= nc < n 
            and not vis[nr][nc] 
            and (nr, nc) != (x_bx, x_by)):
                vis[nr][nc] = True
                q.append((nr,nc,d + 1))
    
    
t = int(input())
for _ in range(t):
    n,sx,sy,ex,ey,bx,by = map(int,input().split())
    print(fn(n,sx,sy,ex,ey,bx,by))
    
    