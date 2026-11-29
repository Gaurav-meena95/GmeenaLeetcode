class DSU:
    def __init__(self, n: int):
        self.parents = list(range(n))
        self.rank = [0] * n

    def getParent(self, a: int) -> int:
        if self.parents[a] != a:
            self.parents[a] = self.getParent(self.parents[a])
        return self.parents[a]

    def union(self, a: int, b: int) -> bool:
        pa, pb = self.getParent(a), self.getParent(b)
        if pa == pb:
            return False
        if self.rank[pa] < self.rank[pb]:
            pa, pb = pb, pa
        self.parents[pb] = pa
        if self.rank[pa] == self.rank[pb]:
            self.rank[pa] += 1
        return True


class Solution:
    def friendRequests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        dsu = DSU(n)
        ans: list[bool] = []

        for a, b in requests:
            pa, pb = dsu.getParent(a), dsu.getParent(b)
            can_merge = True

            if pa != pb:
                for u, v in restrictions:
                    pu, pv = dsu.getParent(u), dsu.getParent(v)
                    if (pa == pu and pb == pv) or (pa == pv and pb == pu):
                        can_merge = False
                        break

            ans.append(can_merge)
            if can_merge:
                dsu.union(a, b)

        return ans