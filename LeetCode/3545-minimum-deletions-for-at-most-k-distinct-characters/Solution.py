class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = {}
        for i in s:
            if i in d:
                d[i] += 1
            else:
                d[i] = 1
        extra = len(d) - k
        if extra <= 0:
            return 0
        counts = sorted(d.values())
        return sum(counts[:extra])