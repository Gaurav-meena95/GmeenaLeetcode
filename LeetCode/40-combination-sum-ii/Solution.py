class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        ans = []
        curr = []
        n = len(candidates)
        def fn(idx,target):
            if target < 0:
                return 
            if target == 0:
                ans.append(curr[:])
                return
            for i in range(idx,n):
                if i > idx and candidates[i] == candidates[i -1]:
                    continue
                curr.append(candidates[i])
                fn(i + 1,target - candidates[i])
                curr.pop()
        fn(0,target)
        return ans