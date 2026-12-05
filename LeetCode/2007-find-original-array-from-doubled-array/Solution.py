class Solution:
    def findOriginalArray(self, changed: list[int]) -> list[int]:
        n = len(changed)
        changed.sort()
        if n % 2 == 1:
            return []
        d = {}
        for i in changed:
            if i in d:
                d[i] += 1
            else:
                d[i] = 1
        print(d)
        ans = []
        for i in changed:
            if d[i] == 0:
                continue
            if  2 * i in d and d[2 * i] > 0 :
                d[2 * i] -= 1
                d[i] -= 1
                ans.append(i)
            else:
                return []
        return ans