t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(map(int,input().split()))
    d = {}
    for i in arr:
        if i in d:
            d[i] += 1
        else:
            d[i] = 1
    uni = 0
    same = 0
    for i in d:
        if d[i] > 1:
            same += d[i]
        else:
            uni += 1

        
    ans = same
    if uni <= 2:
        ans += uni
    else:
        ans += 2
    print(ans)