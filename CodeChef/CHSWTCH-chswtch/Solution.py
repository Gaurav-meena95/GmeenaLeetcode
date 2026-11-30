t = int(input())
for i in range(t):
    n,m = map(int,input().split())
    N_arr = list(map(int,input().split()))
    M_arr = list(map(int,input().split()))
    i = j = 0
    curr = 1
    ans = 0
    while i < n and j < m:
        if N_arr[i] < M_arr[j]:
            event_time = N_arr[i]
            event_ch = 1
            i += 1
        else:
            event_time = M_arr[j]
            event_ch = 2
            j += 1
        if curr != event_ch:
            ans += 1
            curr = event_ch
    while i < n:
        if curr != 1:
            ans += 1
            curr = 1
        i += 1
    while j < m:
        if curr != 2:
            ans += 1
            curr = 2
        j += 1
    print(ans)
            
            
        
                
        