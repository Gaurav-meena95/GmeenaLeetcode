class Solution:
    def minimumTime(self, time: list[int], totalTrips: int) -> int:
        def fn(t):
            count = 0
            for i in time:
                count += t // i
            return count >= totalTrips

        l = 1
        h = min(time) * totalTrips
        while l < h:
            mid = (l + h) // 2
            if fn(mid):
                h = mid 
            else:
                l = mid + 1
        return l