g,r,t = map(int,input().split())
green = 1
red = 0
rem = t % ( g + r )

if rem >= g :
    print('RED')
else:
    print('GREEN')