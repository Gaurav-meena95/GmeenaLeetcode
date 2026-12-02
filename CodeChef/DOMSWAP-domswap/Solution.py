t = int(input())
for _ in range(t):
    n,x,y = map(int,input().split())
    a = list(map(int,input().split()))
    b = list(map(int,input().split()))
    i_x = x - 1
    i_y = y - 1
    low  = min(b[i_x],b[i_y])
    high  = max(b[i_x],b[i_y])
    
    mid_alles = 0
    for i in range(n):
        if i != i_x and i != i_y and low < b[i] < high:
            mid_alles += a[i]
    ans = a[i_x] * a[i_y] + (a[i_x]  +  a[i_y]) * mid_alles
    print(ans)