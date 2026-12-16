t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(map(int,input().split()))
    
    seen = set()
    ans = 0
    for i in range(n):
        if i > 0 and arr[i] != arr[i - 1] and arr[i] in seen:
            ans += 1
        seen.add(arr[i])
    print(ans)