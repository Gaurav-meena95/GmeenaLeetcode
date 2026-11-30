x,p,m = map(int,input().split())
if x >= 5:
    x -= 1
if x * p <= m:
    print('YES')
else:
    print('NO')
    