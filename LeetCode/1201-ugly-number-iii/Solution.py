import math
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = math.lcm(a, b)
        bc = math.lcm(b, c)
        ac = math.lcm(a, c)
        abc = math.lcm(a, b, c)
        def fn(x):
            return (
                x// a 
                + x // b
                + x // c
                - x // ab
                - x // bc
                - x // ac
                + x // abc

            )
        l  = 0
        r  =  2 * 10**9
        while l < r:
            mid = (l+r)//2
            if fn(mid) >= n:
                r = mid
            else:
                l = mid + 1
        return l