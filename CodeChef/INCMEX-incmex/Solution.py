t = int(input())
for  _ in range(t):
    n = int(input())
    arr = list(map(int,input().split()))
    mod = 998244353
    outcom = []
    ans = 1
    for i in range(n-1,-1,-1):
        val = arr[i]
        nxt = {val}
        while outcom and outcom[-1] <=val :
            outcom.pop()
        outcom.append(val)
        ans = (ans * len(outcom) ) % mod
    print(ans)