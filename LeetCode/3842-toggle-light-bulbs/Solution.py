class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d = {}
        for i in bulbs:
            if i in d:
                d[i] = 1 - d[i]
            else:
                d[i] = 1
        ans = []
        for i in d:
            if d[i]:
                ans.append(i)
        ans.sort()
        return ans