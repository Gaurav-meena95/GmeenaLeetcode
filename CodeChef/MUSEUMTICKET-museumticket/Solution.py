t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(map(int,input().split()))
    ans = 0 
    mini = float('inf')
    for i in arr:
        if i < mini:
            mini = i
        ans += mini
    print(ans)
    