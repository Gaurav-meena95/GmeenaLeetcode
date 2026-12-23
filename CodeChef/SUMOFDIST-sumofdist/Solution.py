n = int(input())
for _ in range(n):
    a,b,d = map(int,input().split())
    dist = abs(a-b)
    if d < dist:
        ans = 0
    elif d == dist:
        ans = dist + 1
    else:
        extra = d - dist
        if extra % 2 == 0:
            ans = 2
        else:
            ans = 0
    print(ans)
        