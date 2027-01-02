class Solution:
    def secondHighest(self, s: str) -> int:
        ans = set()
        for i in s:
            if i.isdigit():
                ans.add(int(i))
        if len(ans) < 2:
            return -1
        ss = sorted(ans)
        return ss[-2]