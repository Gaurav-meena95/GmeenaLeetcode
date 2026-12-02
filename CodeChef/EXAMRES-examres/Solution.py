a,b,c = map(int,input().split())
if (a >= 35 and b >= 35 and c >= 35) and (a + b + c )  >= 120:
    print('PASS')
else:
    print('FAIL')