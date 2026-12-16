t = int(input())
for _ in range(t):
    n,s = map(int,input().split())
    Darr = list(map(int,input().split()))
    Aarr = list(map(int,input().split()))
    fast = 0
    possible = True
    for i in range(n):
        d = Darr[i]
        a = Aarr[i]
        if a > 3 * d:
            possible = False
            break
        if a > d:
            req = (a - d + 1)//2
            if req > fast:
                fast = req
    if not possible:
        print(-1)
    else:
        print(s  + 4 * fast)