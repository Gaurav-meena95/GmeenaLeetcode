n = int(input())
arr = list(map(int,input().split()))
ans = 0
r = 0
g = 0
if arr[0] % 2 ==0:
    r = 1
else:
    g = 1

    
for i in range(1,n):
    if g == 1:
        if arr[i] % 2 == 1:
            continue
        else:
            r = 1
            g = 0
            ans += 1
    else:
        if arr[i] % 2 == 0:
            continue
        else:
            r = 0
            g = 1
print(ans)
        
        
        
        
        