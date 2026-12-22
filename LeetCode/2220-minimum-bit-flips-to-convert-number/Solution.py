class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        diff = start ^ goal
        flips = 0
        while diff:
            diff &= diff - 1  
            flips += 1
        return flips