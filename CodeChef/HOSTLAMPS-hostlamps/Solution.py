t = int(input())
for _ in range(t):
    n = int(input())
    arr = [0]* (n + 1)
    for i in range(1,n+1):
        for k in range(i,n + 1,i):
            arr[k] = 1 - arr[k]
        if arr[i] == 1 and i + 1 <= n:
            arr[i + 1] = 1 - arr[i + 1]
    print(sum(arr))