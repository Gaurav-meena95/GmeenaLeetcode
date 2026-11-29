class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        ans = []
        curr = []
        def fn(i):
            if i == n:
                ans.append(curr[:])
                return
            curr.append(nums[i])
            fn(i + 1)
            curr.pop()
            fn(i + 1)
        fn(0)
        return ans