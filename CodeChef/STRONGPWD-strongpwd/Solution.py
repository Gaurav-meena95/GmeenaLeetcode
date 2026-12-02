t = int(input())
for _ in range(t):
    n = int(input())
    s = input()
    ans = 0
    curr = 1
    for i in range(1,n):
        if s[i] == s[i-1]:
            curr += 1
            if curr == 3:
                ans += 1
                curr = 0
        else:
            curr = 1
    print(ans)
    