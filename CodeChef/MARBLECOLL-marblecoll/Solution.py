t = int(input())
for  _ in range(t):
    n = int(input())
    arr = list(map(int,input().split()))
    ans = float('inf')
    for i in range(n):
        c = arr[i]
        cost = c + sum(min(arr[j],2 * c) for j in range(n) if i != j)
        if cost < ans:
            ans = cost
    print(ans)