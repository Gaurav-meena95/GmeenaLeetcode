from collections import deque
t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(map(int,input().split()))
    custo = []
    for i in range(n):
        custo.append((arr[i],i + 1))
    custo.sort()
    ans = []
    for val,idx in custo:
        ans.append(idx)
    print(*ans)