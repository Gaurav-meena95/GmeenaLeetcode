class Solution:
    def xorQueries(self, arr: list[int], queries: list[list[int]]) -> list[int]:
        n = len(arr)
        pref = [0] * (n + 1)
        for i in range(n):
            pref[i + 1] = pref[i] ^ arr[i]

        ans = []
        for u, v in queries:
            ans.append(pref[v + 1] ^ pref[u])
        return ans