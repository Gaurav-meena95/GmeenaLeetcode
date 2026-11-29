class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        n = len(candidates)
        ans = []
        curr = []
        def fn(i,sumn):
            if sumn > target:
                return
            if i == n or sumn == target:
                if sumn == target:
                    ans.append(curr[:])
                return
            curr.append(candidates[i])
            sumn += candidates[i]
            fn(i, sumn)
            ele = curr.pop()
            sumn -= ele
            fn(i + 1, sumn)
        fn(0,0)
        return ans