n = int(input())
for _ in range(n):
    t = int(input())
    s = input()
    ans = 0
    ans = int(s[0])
    for i in range(1,t):
        if s[i] == '1' and s[i - 1] == '1':
            ans += 2
        elif s[i] == '1':
            ans += 1
    print(ans)
            