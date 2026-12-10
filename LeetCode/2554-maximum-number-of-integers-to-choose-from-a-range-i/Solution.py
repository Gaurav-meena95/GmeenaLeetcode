class Solution:
    def maxCount(self, banned: list[int], n: int, maxSum: int) -> int:
        count = 0
        sumn = 0
        s = set(banned)
        for i in range(1, n+1):
            if i not in s:
                sumn += i
                if sumn <= maxSum:
                    count += 1
        return count