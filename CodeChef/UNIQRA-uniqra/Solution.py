t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(map(int,input().split()))
    arr.sort()
    ans = 'YES'
    for i in range(n):
        if arr[i] > i+1:
            ans = 'NO'
    print(ans)
            
        
        